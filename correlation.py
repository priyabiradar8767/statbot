import pandas as pd
import numpy as np
from typing import Dict, Any, List

def compute_correlation_matrix(df: pd.DataFrame) -> Dict[str, Any]:
    numeric_df = df.select_dtypes(include=[np.number]).dropna(how="all")
    if numeric_df.shape[1] < 2:
        return {
            "columns": list(numeric_df.columns),
            "matrix": [],
            "top_pairs": []
        }
        
    corr_df = numeric_df.corr(method="pearson").fillna(0.0)
    cols = [str(c) for c in corr_df.columns]
    
    matrix = []
    for row_idx, row_name in enumerate(cols):
        row_vals = [float(corr_df.iloc[row_idx, col_idx]) for col_idx in range(len(cols))]
        matrix.append(row_vals)
        
    # Extract top strong correlation pairs (excluding self-correlation)
    top_pairs = []
    for i in range(len(cols)):
        for j in range(i + 1, len(cols)):
            val = float(corr_df.iloc[i, j])
            abs_val = abs(val)
            if abs_val >= 0.2:
                strength = "Strong Positive" if val >= 0.7 else ("Moderate Positive" if val >= 0.4 else ("Weak Positive" if val > 0 else ("Strong Negative" if val <= -0.7 else ("Moderate Negative" if val <= -0.4 else "Weak Negative"))))
                top_pairs.append({
                    "column_a": cols[i],
                    "column_b": cols[j],
                    "correlation": round(val, 3),
                    "strength": strength
                })
                
    top_pairs.sort(key=lambda x: abs(x["correlation"]), reverse=True)
    
    return {
        "columns": cols,
        "matrix": matrix,
        "top_pairs": top_pairs[:10]
    }
