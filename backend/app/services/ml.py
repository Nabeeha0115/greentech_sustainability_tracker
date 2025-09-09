import os, joblib, numpy as np
from typing import List, Dict
from pathlib import Path

MODEL_PATH = Path(os.getenv("MODEL_PATH", "ai/models/emissions_model.pkl"))

class MLService:
    def __init__(self):
        if MODEL_PATH.exists():
            self.model = joblib.load(MODEL_PATH)
        else:
            raise FileNotFoundError(f"Model not found at {MODEL_PATH}. Run `python ai/train.py`.")

    def predict(self, records: List[Dict]) -> float:
        X = []
        for r in records:
            X.append([r["energy_kwh"], r["fuel_liters"], r["travel_km"], r.get("production_units", 0.0)])
        X = np.array(X)
        preds = self.model.predict(X)
        return float(preds.sum())  # total CO2e for the batch

    def recommend(self, current: Dict, target_reduction_pct: float = 10.0):
        # Simple heuristics for demo
        recos = []
        energy = current["energy_kwh"]
        fuel = current["fuel_liters"]
        travel = current["travel_km"]

        target = target_reduction_pct

        if energy > 0:
            recos.append(f"Reduce HVAC/lighting baseline by ~{min(15, target)}% via scheduling & sensors.")
            recos.append("Shift 20% of load to off-peak hours to lower grid emission factor.")
            recos.append("Evaluate on-site solar or green tariff for at least 30% of electricity.")

        if fuel > 0:
            recos.append("Switch part of boiler/process heat from diesel to biofuel or electric where feasible.")
            recos.append("Implement maintenance to improve combustion efficiency by 2–5%.")

        if travel > 0:
            recos.append("Consolidate logistics routes and increase vehicle occupancy.")
            recos.append("Pilot EVs for short-haul routes; plan phased fleet transition.")

        recos.append("Set monthly CO₂e budget and monitor with alerts when variance >5%.")
        return recos
