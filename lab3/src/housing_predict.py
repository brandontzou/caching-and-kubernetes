from datetime import datetime
import os

import joblib
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, field_validator
from fastapi_simple_redis_cache.NaiveCache import NaiveCache

app = FastAPI()

# Model expected at lab2/model_pipeline.pkl
MODEL_PATH = os.path.join(os.path.dirname(__file__), "..", "model_pipeline.pkl")

# Redis connection settings for local dev / future Kubernetes deployment
REDIS_URL = os.getenv("REDIS_URL", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", "6379"))
REDIS_DB = int(os.getenv("REDIS_DB", "0"))

app.add_middleware(
    NaiveCache,
    redis_host=REDIS_URL,
    redis_port=REDIS_PORT,
    redis_db=REDIS_DB,
    redis_prefix="w255-cache-prediction",
    redis_ttl=300,
    excluded_paths=["/health", "/hello"],
)

model = None


@app.on_event("startup")
def load_model():
    """
    Best-effort eager load. In some run modes/process models this may not execute
    in the worker that serves requests, so predict() also has a lazy-load fallback.
    """
    global model
    if os.path.exists(MODEL_PATH):
        model = joblib.load(MODEL_PATH)
    else:
        model = None


class HousingRequest(BaseModel):
    # Reject extra fields (autograder requirement)
    model_config = ConfigDict(extra="forbid")

    MedInc: float
    HouseAge: float
    AveRooms: float
    AveBedrms: float
    Population: float
    AveOccup: float
    Latitude: float
    Longitude: float

    @field_validator("Latitude")
    @classmethod
    def validate_latitude(cls, v: float) -> float:
        if not (-90 <= v <= 90):
            raise ValueError("Invalid value for Latitude")
        return v

    @field_validator("Longitude")
    @classmethod
    def validate_longitude(cls, v: float) -> float:
        if not (-180 <= v <= 180):
            raise ValueError("Invalid value for Longitude")
        return v


class HousingResponse(BaseModel):
    prediction: float


class BulkHousingRequest(BaseModel):
    houses: list[HousingRequest]


class BulkHousingResponse(BaseModel):
    predictions: list[float]


@app.get("/health")
def health() -> dict:
    return {"time": datetime.utcnow().isoformat()}


@app.get("/hello")
def hello(name: str) -> dict:
    return {"message": f"Hello {name}"}


@app.post("/predict", response_model=HousingResponse)
def predict(payload: HousingRequest) -> HousingResponse:
    global model

    # Robust fallback: lazy-load if startup didn't load it
    if model is None:
        if not os.path.exists(MODEL_PATH):
            raise HTTPException(status_code=503, detail="Model not loaded.")
        model = joblib.load(MODEL_PATH)

    try:
        features = [[
            payload.MedInc,
            payload.HouseAge,
            payload.AveRooms,
            payload.AveBedrms,
            payload.Population,
            payload.AveOccup,
            payload.Latitude,
            payload.Longitude,
        ]]
        y_pred = model.predict(features)
        return HousingResponse(prediction=float(y_pred[0]))
    except Exception:
        raise HTTPException(status_code=400, detail="Prediction failed.")


@app.post("/bulk-predict", response_model=BulkHousingResponse)
def multi_predict(payload: BulkHousingRequest) -> BulkHousingResponse:
    global model

    # Robust fallback: lazy-load if startup didn't load it
    if model is None:
        if not os.path.exists(MODEL_PATH):
            raise HTTPException(status_code=503, detail="Model not loaded.")
        model = joblib.load(MODEL_PATH)

    try:
        features = [
            [
                house.MedInc,
                house.HouseAge,
                house.AveRooms,
                house.AveBedrms,
                house.Population,
                house.AveOccup,
                house.Latitude,
                house.Longitude,
            ]
            for house in payload.houses
        ]
        y_pred = model.predict(features)
        return BulkHousingResponse(predictions=[float(pred) for pred in y_pred])
    except Exception:
        raise HTTPException(status_code=400, detail="Prediction failed.")