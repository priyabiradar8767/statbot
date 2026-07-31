import pandas as pd
import numpy as np
import math
from typing import Dict, Any, List

def sanitize_val(val):
    if pd.isna(val) or val is None or (isinstance(val, float) and (math.isnan(val) or math.isinf(val))):
        return None
    if isinstance(val, (np.integer, np.int64, np.int32)):
        return int(val)
    if isinstance(val, (np.floating, np.float64, np.float32)):
        return float(val)
    return str(val)

def profile_dataset(df: pd.DataFrame, filename: str, dataset_id: str, file_size: int) -> Dict[str, Any]:
    row_count = len(df)
    column_count = len(df.columns)
    
    columns_profile = []
    numeric_cols = []
    categorical_cols = []
    date_cols = []
    
    total_missing_cells = 0
    total_cells = row_count * max(column_count, 1)
    
    for col in df.columns:
        series = df[col]
        missing_cnt = int(series.isna().sum())
        total_missing_cells += missing_cnt
        missing_pct = round((missing_cnt / row_count) * 100, 2) if row_count > 0 else 0.0
        unique_cnt = int(series.nunique(dropna=True))
        
        # Datatype detection
        dtype_str = str(series.dtype)
        is_numeric = pd.api.types.is_numeric_dtype(series)
        is_date = pd.api.types.is_datetime64_any_dtype(series)
        
        # Try converting string dates
        if not is_numeric and not is_date and dtype_str == 'object':
            sample_non_null = series.dropna().head(100)
            if len(sample_non_null) > 0:
                try:
                    converted = pd.to_datetime(sample_non_null, errors='coerce')
                    if converted.notna().sum() > 0.8 * len(sample_non_null):
                        is_date = True
                except Exception:
                    pass

        sample_vals = [sanitize_val(v) for v in series.dropna().head(5).tolist()]
        
        stats = None
        if is_numeric:
            numeric_cols.append(col)
            clean_series = series.dropna()
            if len(clean_series) > 0:
                stats = {
                    "min": float(clean_series.min()),
                    "max": float(clean_series.max()),
                    "mean": float(clean_series.mean()),
                    "median": float(clean_series.median()),
                    "std": float(clean_series.std()) if len(clean_series) > 1 else 0.0,
                    "q25": float(clean_series.quantile(0.25)),
                    "q75": float(clean_series.quantile(0.75)),
                    "skew": float(clean_series.skew()) if len(clean_series) > 2 else 0.0
                }
        elif is_date:
            date_cols.append(col)
        else:
            categorical_cols.append(col)
            
        columns_profile.append({
            "name": str(col),
            "dtype": "numeric" if is_numeric else ("datetime" if is_date else "categorical"),
            "missing_count": missing_cnt,
            "missing_percentage": missing_pct,
            "unique_count": unique_cnt,
            "sample_values": sample_vals,
            "stats": stats
        })
        
    # Data Quality Score calculation
    missing_ratio = (total_missing_cells / total_cells) if total_cells > 0 else 0
    duplicate_rows = int(df.duplicated().sum())
    duplicate_ratio = (duplicate_rows / row_count) if row_count > 0 else 0
    
    quality_score = max(5.0, round((1.0 - (missing_ratio * 0.6 + duplicate_ratio * 0.4)) * 100, 1))
    
    # Preview data (first 25 rows)
    preview_df = df.head(25).copy()
    preview_records = []
    for record in preview_df.to_dict(orient="records"):
        clean_rec = {str(k): sanitize_val(v) for k, v in record.items()}
        preview_records.append(clean_rec)
        
    # Generate intelligent suggested questions
    suggested_q = []
    if len(numeric_cols) >= 2:
        suggested_q.append(f"What is the correlation between {numeric_cols[0]} and {numeric_cols[1]}?")
        suggested_q.append(f"Show me the top statistical distribution of {numeric_cols[0]}.")
    if len(categorical_cols) >= 1 and len(numeric_cols) >= 1:
        suggested_q.append(f"Which {categorical_cols[0]} has the highest average {numeric_cols[0]}?")
    if len(numeric_cols) >= 1:
        suggested_q.append(f"Are there any outliers in {numeric_cols[0]}?")
    suggested_q.append("Provide an executive summary of key business risks and opportunities in this dataset.")

    overview_text = f"Dataset '{filename}' contains {row_count:,} rows and {column_count} columns ({len(numeric_cols)} numerical, {len(categorical_cols)} categorical). Overall Data Health Score is {quality_score}% with {total_missing_cells:,} missing value entries."

    return {
        "dataset_id": dataset_id,
        "filename": filename,
        "row_count": row_count,
        "column_count": column_count,
        "quality_score": quality_score,
        "file_size_bytes": file_size,
        "columns": columns_profile,
        "numeric_columns": numeric_cols,
        "categorical_columns": categorical_cols,
        "date_columns": date_cols,
        "preview_data": preview_records,
        "suggested_questions": suggested_q,
        "executive_overview": overview_text
    }
