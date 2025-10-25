from fastapi import FastAPI
from app.schema import HeartInput
import joblib
import numpy as np
import os
from typing import Dict

app = FastAPI(title="Heart Disease Prediction API")

# Load model and encoders
model_path = os.path.join(os.path.dirname(__file__), "..", "model", "heart_model.joblib")
model_dict = joblib.load(model_path)
model = model_dict['model']
label_encoders = model_dict['label_encoders']
features = model_dict['features']

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/info")
def info():
    return {
        "model": "Logistic Regression",
        "features": features,
        "categorical_features": {
            "ChestPain": list(label_encoders['ChestPain'].classes_),
            "Thal": list(label_encoders['Thal'].classes_)
        }
    }

@app.post("/predict")
def predict(data: HeartInput):
    # Create feature array with proper encoding
    feature_dict = data.dict()
    
    # Encode categorical variables
    feature_dict['ChestPain'] = label_encoders['ChestPain'].transform([feature_dict['ChestPain']])[0]
    feature_dict['Thal'] = label_encoders['Thal'].transform([feature_dict['Thal']])[0]
    
    # Create feature array in correct order
    X = np.array([[feature_dict[feature] for feature in features]])
    # Make prediction and decode result
    y_pred = model.predict(X)[0]
    prediction_label = label_encoders['target'].inverse_transform([y_pred])[0]
    
    # Get prediction probability
    prob = model.predict_proba(X)[0]
    probability = prob[1] if y_pred == 1 else prob[0]
    
    return {
        "heart_disease": prediction_label == "Yes",
        "probability": float(probability),
        "label": prediction_label
    }
