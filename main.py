from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import joblib
import numpy as np

# Load trained model
model = joblib.load("model.pkl")

app = FastAPI(title="House Price Prediction API", description="API for predicting house prices")

# Input schema
class PredictionInput(BaseModel):
    area: float
    bedrooms: int
    bathrooms: int
    stories: int

class PredictionOutput(BaseModel):
    price: float

@app.get("/")
def health_check():
    return {"status": "healthy", "message": "API running"}

@app.post("/predict", response_model=PredictionOutput)
def predict(input_data: PredictionInput):
    try:
        features = np.array([[input_data.area,
                              input_data.bedrooms,
                              input_data.bathrooms,
                              input_data.stories]])
        prediction = model.predict(features)[0]
        return PredictionOutput(price=float(prediction))
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/model-info")
def model_info():
    return {
        "model_type": "Linear Regression",
        "problem_type": "regression",
        "features": ["area", "bedrooms", "bathrooms", "stories"]
    }