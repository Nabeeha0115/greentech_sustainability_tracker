# GreenTech — AI-Powered Sustainability Tracker

A full-stack reference implementation that ingests sustainability-related activity data (IoT + uploads),
stores it in MongoDB, predicts carbon emissions (CO₂e) with a lightweight ML model,
and recommends actions to hit ESG targets.

## Tech Stack
- **Frontend**: Streamlit dashboard
- **Backend**: FastAPI
- **DB**: MongoDB
- **AI**: scikit-learn (LinearRegression), joblib, pandas
- **Container/Orchestration**: Docker, docker-compose

## One-Command Start (with Docker)
```bash
# 1) Create .env from sample
cp .env.example .env
# (optional) edit variables in .env
# 2) Start services
docker compose up --build
# Frontend: http://localhost:8501
# Backend Docs: http://localhost:8000/docs
# Mongo Express: http://localhost:8081
```

## Local (no Docker)
```bash
# Backend
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r backend/requirements.txt
uvicorn backend.app.main:app --reload

# AI (train model)
pip install -r ai/requirements.txt
python ai/train.py

# Frontend
pip install -r frontend/requirements.txt
streamlit run frontend/app.py
```

## Workflow
1. **Ingest**: Send IoT-like payloads to `/ingest` or upload CSV in the Streamlit app.
2. **Store**: Data lands in MongoDB `greentech.metrics`.
3. **Predict**: `/predict` takes a time window or a batch and returns emissions estimates.
4. **Recommend**: `/recommendations` suggests actions to hit target ESG goal (e.g., -10% CO₂e).

## Repo Layout
```
backend/         # FastAPI service
ai/              # Model training & inference
frontend/        # Streamlit dashboard
ingestion/       # Simple simulators to push data
data/            # Sample data
infra/           # Docker + compose
```

## Security & Notes
- This is a reference starter. Review and harden before production.
- Replace toy features with real ones (e.g., proper auth, real IoT ingestion).
- The model is intentionally simple; swap with your preferred architecture later.
```

