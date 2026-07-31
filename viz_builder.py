import pandas as pd
import numpy as np
from typing import Dict, Any, Optional

def sanitize_list(lst):
    cleaned = []
    for item in lst:
        if pd.isna(item) or item is None:
            cleaned.append(None)
        elif isinstance(item, (np.integer, np.int64, np.int32)):
            cleaned.append(int(item))
        elif isinstance(item, (np.floating, np.float64, np.float32)):
            cleaned.append(float(item))
        else:
            cleaned.append(str(item))
    return cleaned

def generate_chart_spec(df: pd.DataFrame, chart_type: str, x_col: str, y_col: Optional[str] = None, title: Optional[str] = None) -> Dict[str, Any]:
    title_text = title or f"{chart_type.capitalize()} Analysis of {x_col}" + (f" vs {y_col}" if y_col else "")
    
    if chart_type == "bar":
        if y_col and y_col in df.columns:
            grouped = df.groupby(x_col)[y_col].mean().reset_index().head(15)
            x_vals = sanitize_list(grouped[x_col].tolist())
            y_vals = sanitize_list(grouped[y_col].tolist())
        else:
            val_counts = df[x_col].value_counts().head(15)
            x_vals = sanitize_list(val_counts.index.tolist())
            y_vals = sanitize_list(val_counts.values.tolist())
            
        return {
            "type": "bar",
            "title": title_text,
            "data": [{
                "x": x_vals,
                "y": y_vals,
                "type": "bar",
                "marker": {"color": "#10b981"}
            }],
            "layout": {
                "title": title_text,
                "xaxis": {"title": x_col},
                "yaxis": {"title": y_col or "Count"},
                "paper_bgcolor": "rgba(0,0,0,0)",
                "plot_bgcolor": "rgba(0,0,0,0)",
                "font": {"color": "#f8fafc"}
            }
        }
        
    elif chart_type == "line":
        sub_df = df.head(100)
        x_vals = sanitize_list(sub_df[x_col].tolist())
        y_vals = sanitize_list(sub_df[y_col].tolist()) if y_col and y_col in df.columns else list(range(len(sub_df)))
        
        return {
            "type": "line",
            "title": title_text,
            "data": [{
                "x": x_vals,
                "y": y_vals,
                "type": "scatter",
                "mode": "lines+markers",
                "line": {"color": "#10b981", "width": 3},
                "marker": {"color": "#34d399", "size": 6}
            }],
            "layout": {
                "title": title_text,
                "xaxis": {"title": x_col},
                "yaxis": {"title": y_col or "Value"},
                "paper_bgcolor": "rgba(0,0,0,0)",
                "plot_bgcolor": "rgba(0,0,0,0)",
                "font": {"color": "#f8fafc"}
            }
        }
        
    elif chart_type == "scatter":
        sub_df = df.dropna(subset=[x_col, y_col]).head(200) if y_col else df.head(200)
        x_vals = sanitize_list(sub_df[x_col].tolist())
        y_vals = sanitize_list(sub_df[y_col].tolist()) if y_col else list(range(len(sub_df)))
        
        return {
            "type": "scatter",
            "title": title_text,
            "data": [{
                "x": x_vals,
                "y": y_vals,
                "mode": "markers",
                "type": "scatter",
                "marker": {
                    "color": "#10b981",
                    "size": 8,
                    "opacity": 0.8
                }
            }],
            "layout": {
                "title": title_text,
                "xaxis": {"title": x_col},
                "yaxis": {"title": y_col or "Index"},
                "paper_bgcolor": "rgba(0,0,0,0)",
                "plot_bgcolor": "rgba(0,0,0,0)",
                "font": {"color": "#f8fafc"}
            }
        }
        
    elif chart_type == "box":
        vals = sanitize_list(df[x_col].dropna().tolist())
        return {
            "type": "box",
            "title": title_text,
            "data": [{
                "y": vals,
                "type": "box",
                "name": x_col,
                "marker": {"color": "#10b981"},
                "boxpoints": "outliers"
            }],
            "layout": {
                "title": title_text,
                "paper_bgcolor": "rgba(0,0,0,0)",
                "plot_bgcolor": "rgba(0,0,0,0)",
                "font": {"color": "#f8fafc"}
            }
        }

    # Default fallback chart
    val_counts = df[x_col].value_counts().head(10)
    return {
        "type": "bar",
        "title": title_text,
        "data": [{
            "x": sanitize_list(val_counts.index.tolist()),
            "y": sanitize_list(val_counts.values.tolist()),
            "type": "bar",
            "marker": {"color": "#10b981"}
        }],
        "layout": {
            "title": title_text,
            "paper_bgcolor": "rgba(0,0,0,0)",
            "plot_bgcolor": "rgba(0,0,0,0)",
            "font": {"color": "#f8fafc"}
        }
    }
