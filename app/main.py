from fastapi import FastAPI
import joblib
import pandas as pd
from pathlib import Path

from app.schemas import HeartDiseaseInput

#Create FastAPI app
app = FastAPI(
    title="Heart Disease Prediction API",
    description="An API that predicts the likelihood of heart disease based on patient data.",
    version="1.0"
)

# Load trained model
MODEL_PATH = Path(__file__).resolve().parent.parent / "model" / "heart_model.joblib"

model = joblib.load(MODEL_PATH)


@app.get("/")
def home():
    return {
        "message": "Welcome to the Heart Disease Prediction API. Use the /predict endpoint to get predictions."
    }
    
@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/info")
def info():
    return {
        "model":"Logistic Regression",
        "problem_type":"Binary Classification"
    }
    
    
@app.post("/predict")
def predict(data:HeartDiseaseInput):
    input_data = pd.DataFrame([data.model_dump()])
    prediction = model.predict(input_data)[0]
    return {
        "heart_disease": bool(prediction)
    }