from fastapi import FastAPI
from app.api.v1.predict import predict_router


def create_app() -> FastAPI:
    app = FastAPI(title="Price Prediction")
    app.include_router(predict_router)
    return app
