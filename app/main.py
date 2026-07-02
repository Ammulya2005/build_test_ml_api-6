from fastapi import FastAPI
from app.schemas import IrisInput
from app.predictor import predict_species

app = FastAPI(
    title="Iris Prediction API",
    version="1.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Iris Prediction API"
    }


@app.get("/health")
def health():
    return {
        "status": "API is Running"
    }


@app.post("/predict")
def predict(data: IrisInput):

    prediction = predict_species(data)

    return {
        "prediction": prediction
    }