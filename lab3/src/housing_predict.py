import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from joblib import load
from pydantic import BaseModel

logger = logging.getLogger(__name__)
model = None

LOCAL_REDIS_URL = "redis://localhost"
LOCAL_REDIS_PORT = 6379


@asynccontextmanager
async def lifespan_mechanism(app: FastAPI):
    logging.info("Starting up Lab3 API")

    # Load the Model on Startup
    global model
    model = load("model_pipeline.pkl")

    yield
    # We don't need a shutdown event for our system, but we could put something
    # here after the yield to deal with things during shutdown
    logging.info("Shutting down Lab3 API")


sub_application_housing_predict = FastAPI(lifespan=lifespan_mechanism)

REDIS_HOST_URL = ...  # TODO: replace this according to the Lab Requirements
REDIS_HOST_PORT = ...  # TODO: replace this according to the Lab Requirements

sub_application_housing_predict.add_middleware(
    ...
)  # TODO: replace this according to Lab Requirements


class House(BaseModel):
    # TODO: Add things to this model, you must use this for your application
    ...


class ListHouses(BaseModel):
    # TODO: Add things to this model, you must use this for your application
    ...


class SingleHousePrediction(BaseModel):
    # TODO: Add things to this model, you must use this for your application
    ...


class MultiHousePrediction(BaseModel):
    # TODO: Add things to this model, you must use this for your application
    ...


# Do not change this function name.
# See the Input Vectorization subsection in the readme for more instructions
@sub_application_housing_predict.post("/bulk-predict")
async def multi_predict():
    pass
