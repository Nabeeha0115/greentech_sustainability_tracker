from fastapi import APIRouter, HTTPException
from fastapi import Body
from typing import List, Optional
from .schemas import MetricIn, PredictRequest, RecommendRequest, Metric
from ..services.db import MongoService
from ..services.ml import MLService

router = APIRouter()

@router.get("/health")
def health():
    return {"status": "ok"}

@router.post("/ingest", response_model=dict)
def ingest(metric: MetricIn):
    ms = MongoService()
    inserted_id = ms.insert_metric(metric.model_dump())
    return {"inserted_id": str(inserted_id)}

@router.get("/metrics", response_model=List[Metric])
def get_metrics(limit: int = 100):
    ms = MongoService()
    docs = ms.get_metrics(limit=limit)
    return docs

@router.post("/predict", response_model=dict)
def predict(req: PredictRequest):
    ml = MLService()
    try:
        pred = ml.predict(req.records)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    return {"predicted_co2e": float(pred)}

@router.post("/recommendations", response_model=dict)
def recommendations(req: RecommendRequest):
    ml = MLService()
    reco = ml.recommend(req.current, target_reduction_pct=req.target_reduction_pct)
    return {"recommendations": reco}
