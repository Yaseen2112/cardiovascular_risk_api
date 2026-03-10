import joblib
import numpy as np
from .risk_score import statistical_risk_score

# Load model and scaler
model = joblib.load("models/model.pkl")
scaler = joblib.load("models/scaler.pkl")

feature_names = [
 "age","sex","cp","trestbps","chol","fbs",
 "restecg","thalach","exang","oldpeak",
 "slope","ca","thal"
]


def predict_risk(data: dict):

    # Convert input to array
    features = np.array([[
        data["age"],
        data["sex"],
        data["cp"],
        data["trestbps"],
        data["chol"],
        data["fbs"],
        data["restecg"],
        data["thalach"],
        data["exang"],
        data["oldpeak"],
        data["slope"],
        data["ca"],
        data["thal"]
    ]])

    # Scale features
    features_scaled = scaler.transform(features)

    # ML probability
    ml_probability = model.predict_proba(features_scaled)[0][1]

    ml_score = ml_probability * 100

    # Statistical score
    stat_score = statistical_risk_score(data)

    # Hybrid score
    if stat_score > 60:
        final_score = max(ml_score, stat_score)
    else:
        final_score = 0.7 * ml_score + 0.3 * stat_score

    importance = model.feature_importances_

    top_indices = np.argsort(importance)[-3:]

    top_features = [feature_names[i] for i in top_indices]

    return {
        "ml_probability": round(ml_probability, 3),
        "ml_score": round(ml_score, 2),
        "statistical_score": stat_score,
        "final_risk_score": round(final_score, 2),
        "top_risk_factors": top_features
    }