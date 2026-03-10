from predict import predict_risk

sample = {
    "age": 55,
    "sex": 1,
    "cp": 0,
    "trestbps": 140,
    "chol": 250,
    "fbs": 0,
    "restecg": 1,
    "thalach": 120,
    "exang": 1,
    "oldpeak": 2.3,
    "slope": 2,
    "ca": 0,
    "thal": 2
}

result = predict_risk(sample)

print(result)