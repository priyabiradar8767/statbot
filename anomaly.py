import pandas as pd
import numpy as np
from typing import List, Dict, Any

def detect_outliers(df: pd.DataFrame) -> List[Dict[str, Any]]:
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    outlier_results = []
    
    for col in numeric_cols:
        series = df[col].dropna()
        if len(series) < 5:
            continue
            
        q25 = series.quantile(0.25)
        q75 = series.quantile(0.75)
        iqr = q75 - q25
        
        lower_bound = float(q25 - 1.5 * iqr)
        upper_bound = float(q75 + 1.5 * iqr)
        
        outliers = series[(series < lower_bound) | (series > upper_bound)]
        outlier_count = len(outliers)
        outlier_pct = round((outlier_count / len(series)) * 100, 2)
        
        outlier_vals = [float(v) for v in outliers.head(10).tolist()]
        
        outlier_results.append({
            "column": str(col),
            "outlier_count": outlier_count,
            "outlier_percentage": outlier_pct,
            "lower_bound": lower_bound,
            "upper_bound": upper_bound,
            "outlier_values": outlier_vals,
            "severity": "High" if outlier_pct > 5.0 else ("Moderate" if outlier_pct > 1.0 else "Low")
        })
        
    return outlier_results

def analyze_missing_values(df: pd.DataFrame) -> List[Dict[str, Any]]:
    missing_info = []
    total_rows = len(df)
    
    for col in df.columns:
        cnt = int(df[col].isna().sum())
        if cnt > 0:
            pct = round((cnt / total_rows) * 100, 2)
            missing_info.append({
                "column": str(col),
                "missing_count": cnt,
                "missing_percentage": pct,
                "recommendation": "Impute with median" if pd.api.types.is_numeric_dtype(df[col]) else "Fill with 'Unknown' category"
            })
            
    return sorted(missing_info, key=lambda x: x["missing_percentage"], reverse=True)
