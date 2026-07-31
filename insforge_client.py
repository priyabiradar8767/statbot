import os
import json
import uuid
from typing import Dict, Any, List, Optional
import requests

INSFORGE_HOST = os.getenv("INSFORGE_HOST", "https://zwsz8d7v.us-east.insforge.app")
INSFORGE_API_KEY = os.getenv("INSFORGE_API_KEY", "ik_2e43195215b55262201deb2be5ef1c36")

# In-memory storage cache for fast fallback
DATASET_STORE: Dict[str, Dict[str, Any]] = {}
ANALYSIS_HISTORY: List[Dict[str, Any]] = []

def save_dataset_metadata(dataset_id: str, profile_data: Dict[str, Any], df_raw: Any, user_id: Optional[str] = None):
    DATASET_STORE[dataset_id] = {
        "profile": profile_data,
        "dataframe": df_raw,
        "user_id": user_id
    }
    
    # Add to history feed
    history_entry = {
        "dataset_id": dataset_id,
        "filename": profile_data.get("filename"),
        "row_count": profile_data.get("row_count"),
        "column_count": profile_data.get("column_count"),
        "quality_score": profile_data.get("quality_score"),
        "upload_timestamp": profile_data.get("upload_timestamp"),
        "executive_overview": profile_data.get("executive_overview"),
        "user_id": user_id
    }
    ANALYSIS_HISTORY.insert(0, history_entry)
    
    # Sync with InsForge backend dataset_runs table via REST endpoint
    try:
        url = f"{INSFORGE_HOST}/rest/v1/dataset_runs"
        headers = {
            "apikey": INSFORGE_API_KEY,
            "Authorization": f"Bearer {INSFORGE_API_KEY}",
            "Content-Type": "application/json",
            "Prefer": "return=representation"
        }
        db_payload = {
            "dataset_id": dataset_id,
            "filename": profile_data.get("filename"),
            "row_count": profile_data.get("row_count"),
            "column_count": profile_data.get("column_count"),
            "quality_score": profile_data.get("quality_score"),
            "executive_overview": profile_data.get("executive_overview"),
        }
        if user_id:
            db_payload["user_id"] = user_id

        requests.post(url, json=[db_payload], headers=headers, timeout=3)
    except Exception as e:
        print(f"InsForge REST Sync warning: {e}")

def get_dataset_by_id(dataset_id: str) -> Optional[Dict[str, Any]]:
    return DATASET_STORE.get(dataset_id)

def get_all_history(user_id: Optional[str] = None) -> List[Dict[str, Any]]:
    # Try fetching user-scoped records from InsForge REST DB first
    try:
        url = f"{INSFORGE_HOST}/rest/v1/dataset_runs?select=*"
        if user_id:
            url += f"&user_id=eq.{user_id}"
        headers = {
            "apikey": INSFORGE_API_KEY,
            "Authorization": f"Bearer {INSFORGE_API_KEY}"
        }
        res = requests.get(url, headers=headers, timeout=3)
        if res.status_code == 200:
            db_rows = res.json()
            if db_rows and len(db_rows) > 0:
                history_list = []
                for row in db_rows:
                    history_list.append({
                        "dataset_id": row.get("dataset_id"),
                        "filename": row.get("filename"),
                        "row_count": row.get("row_count"),
                        "column_count": row.get("column_count"),
                        "quality_score": float(row.get("quality_score", 100)),
                        "upload_timestamp": row.get("created_at"),
                        "executive_overview": row.get("executive_overview"),
                        "user_id": row.get("user_id")
                    })
                return history_list
    except Exception as e:
        print(f"InsForge REST history fetch fallback: {e}")

    # Fallback to local memory filter
    if user_id:
        return [h for h in ANALYSIS_HISTORY if h.get("user_id") == user_id or h.get("user_id") is None]
    return ANALYSIS_HISTORY
