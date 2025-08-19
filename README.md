# House Price Prediction API

## 📌 Problem
Predict house prices based on features: area, bedrooms, bathrooms, stories.

## 📌 Model
- Algorithm: Linear Regression
- Dataset: Kaggle House Prices Dataset
- Features: area, bedrooms, bathrooms, stories

## 📌 Endpoints
- `GET /` → Health check
- `POST /predict` → Predict house price
- `GET /model-info` → Model details

## 📌 Example Request
```json
{
  "area": 2000,
  "bedrooms": 3,
  "bathrooms": 2,
  "stories": 2
}
