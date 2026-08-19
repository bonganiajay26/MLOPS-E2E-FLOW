from pathlib import Path
import time
import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from prometheus_client import Counter, Histogram, make_asgi_app

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "artifacts" / "model.joblib"

app = FastAPI(
    title="MLOps Churn Prediction API",
    version="1.0.0",
    description="Interview-friendly model serving example",
)

REQUESTS = Counter(
    "prediction_requests_total",
    "Total prediction requests",
    ["status"],
)
LATENCY = Histogram(
    "prediction_latency_seconds",
    "Prediction request latency in seconds",
)

metrics_app = make_asgi_app()
app.mount("/metrics", metrics_app)

class PredictionRequest(BaseModel):
    age: int = Field(ge=18, le=100)
    monthly_charges: float = Field(ge=0)
    tenure_months: int = Field(ge=0)
    support_tickets: int = Field(ge=0)
    contract_type: str

class PredictionResponse(BaseModel):
    churn_prediction: int
    churn_probability: float

def load_model():
    if not MODEL_PATH.exists():
        return None
    return joblib.load(MODEL_PATH)

model = load_model()

@app.get("/health")
def health():
    return {
        "status": "ok" if model is not None else "model_missing",
        "model_loaded": model is not None,
    }

@app.post("/predict", response_model=PredictionResponse)
def predict(payload: PredictionRequest):
    global model
    start = time.perf_counter()

    try:
        if model is None:
            model = load_model()
        if model is None:
            REQUESTS.labels(status="error").inc()
            raise HTTPException(
                status_code=503,
                detail="Model not available. Run training first.",
            )

        if payload.contract_type not in {
            "month-to-month",
            "one-year",
            "two-year",
        }:
            REQUESTS.labels(status="error").inc()
            raise HTTPException(
                status_code=422,
                detail="Invalid contract_type",
            )

        frame = pd.DataFrame([payload.model_dump()])
        prediction = int(model.predict(frame)[0])
        probability = float(model.predict_proba(frame)[0][1])

        REQUESTS.labels(status="success").inc()
        return PredictionResponse(
            churn_prediction=prediction,
            churn_probability=round(probability, 4),
        )
    finally:
        LATENCY.observe(time.perf_counter() - start)
