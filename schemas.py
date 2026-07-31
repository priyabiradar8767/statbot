from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class UserLogin(BaseModel):
    email: str
    password: str

class UserRegister(BaseModel):
    name: str
    email: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: Dict[str, Any]

class ColumnProfile(BaseModel):
    name: str
    dtype: str
    missing_count: int
    missing_percentage: float
    unique_count: int
    sample_values: List[Any]
    stats: Optional[Dict[str, float]] = None

class DatasetProfileResponse(BaseModel):
    dataset_id: str
    filename: str
    row_count: int
    column_count: int
    quality_score: float
    file_size_bytes: int
    upload_timestamp: str
    columns: List[ColumnProfile]
    numeric_columns: List[str]
    categorical_columns: List[str]
    date_columns: List[str]
    preview_data: List[Dict[str, Any]]
    suggested_questions: List[str]
    executive_overview: str

class CorrelationPair(BaseModel):
    column_a: str
    column_b: str
    correlation: float
    strength: str

class OutlierSummary(BaseModel):
    column: str
    outlier_count: int
    outlier_percentage: float
    lower_bound: float
    upper_bound: float
    outlier_values: List[float]

class QueryRequest(BaseModel):
    dataset_id: str
    question: str

class QueryResponse(BaseModel):
    question: str
    answer_text: str
    sql_explanation: Optional[str] = None
    python_code: Optional[str] = None
    table_data: Optional[Dict[str, Any]] = None
    chart_type: Optional[str] = None
    chart_spec: Optional[Dict[str, Any]] = None
    key_takeaways: List[str] = []
    suggested_followups: List[str] = []



class ReportRequest(BaseModel):
    dataset_id: str
    title: Optional[str] = "InsightPilot AI Executive Data Report"
    sections: List[str] = ["overview", "quality", "correlations", "outliers", "insights", "recommendations"]

class ReportResponse(BaseModel):
    report_id: str
    dataset_id: str
    title: str
    generated_at: str
    executive_summary: str
    key_findings: List[str]
    action_items: List[str]
    quality_score: float
    pdf_url: Optional[str] = None

class CompareRequest(BaseModel):
    dataset_id_a: str
    dataset_id_b: str
