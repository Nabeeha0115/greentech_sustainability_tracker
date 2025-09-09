from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

class MetricIn(BaseModel):
    timestamp: datetime
    site: str = Field(..., examples=["Plant-A"])
    energy_kwh: float = 0.0
    fuel_liters: float = 0.0
    travel_km: float = 0.0
    production_units: float = 0.0

class Metric(MetricIn):
    id: str | None = None

class PredictRecord(BaseModel):
    energy_kwh: float
    fuel_liters: float
    travel_km: float
    production_units: float = 0.0

class PredictRequest(BaseModel):
    records: List[PredictRecord]

class RecommendRequest(BaseModel):
    current: PredictRecord
    target_reduction_pct: float = 10.0
