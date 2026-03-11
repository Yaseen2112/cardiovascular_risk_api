# Cardiovascular Risk Prediction API

A production-ready Machine Learning API that predicts cardiovascular disease risk using clinical patient data and automatically generates patient reports.

The application is built using FastAPI, containerized with Docker, and deployed on the cloud using Render.

---

## Live API

Access the deployed API here:

https://cardiovascular-risk-api.onrender.com/docs

---

## Project Overview

Cardiovascular diseases are one of the leading causes of death globally.  
This project provides an automated system that predicts cardiovascular risk using patient clinical features and generates a structured medical report.

The system exposes a REST API for real-time predictions and can be integrated into healthcare applications.

---

## Features

- Machine Learning based cardiovascular risk prediction
- REST API built using FastAPI
- Automatic PDF medical report generation
- Docker containerized application
- Cloud deployment using Render
- Interactive Swagger UI for API testing

---

## Tech Stack

- Python
- FastAPI
- Scikit-learn
- Docker
- Render
- Pandas
- NumPy

---

## System Architecture

```
User / Client
      │
      ▼
FastAPI REST API
      │
      ▼
Data Validation (Pydantic Schema)
      │
      ▼
Preprocessing Pipeline
      │
      ▼
Machine Learning Model
      │
      ▼
Risk Prediction
      │
      ▼
PDF Report Generator
      │
      ▼
Docker Container
      │
      ▼
Render Cloud Deployment
```

---

## API Endpoint

### POST `/predict`

Predict cardiovascular disease risk.

### Example Request

```json
{
  "age": 55,
  "sex": 1,
  "cp": 2,
  "trestbps": 140,
  "chol": 245,
  "fbs": 1,
  "restecg": 1,
  "thalach": 150,
  "exang": 0,
  "oldpeak": 1.2,
  "slope": 1,
  "ca": 1,
  "thal": 2
}
```

### Example Response

```json
{
  "prediction": "High Risk",
  "risk_score": 0.82
}
```

---

## Model Training

The machine learning model was trained using the **UCI Heart Disease dataset**.

Training pipeline:

1. Data Cleaning  
2. Feature Engineering  
3. Feature Scaling  
4. Model Training using Random Forest Classifier  
5. Model Serialization using Pickle  

Generated artifacts:

```
models/model.pkl
models/scaler.pkl
```

---

## Running Locally

Clone the repository

```
git clone https://github.com/Yaseen2112/cardiovascular-risk-api
```

Navigate to the project directory

```
cd cardiovascular-risk-api
```

Install dependencies

```
pip install -r requirements.txt
```

Run the API

```
uvicorn src.main:app --reload
```

Open in browser

```
http://127.0.0.1:8000/docs
```

---

## Deployment

The application is containerized using Docker and deployed on Render Cloud.

Deployment workflow:

```
Local Development
        │
        ▼
Docker Containerization
        │
        ▼
GitHub Repository
        │
        ▼
Render Cloud Deployment
```

---

---

## Project Highlights

* Built an **end-to-end Machine Learning system** for cardiovascular disease risk prediction.
* Designed and implemented a **RESTful API using FastAPI** for real-time model inference.
* Implemented **data validation using Pydantic schemas** to ensure correct API input structure.
* Containerized the entire application using **Docker** for consistent and portable deployment.
* Deployed the production-ready ML API on **Render cloud platform**.
* Integrated **automated PDF report generation** for patient risk analysis.
* Enabled **interactive testing using Swagger UI documentation**.

---

## Future Improvements

- Add authentication for API access
- Add model monitoring and logging
- Add CI/CD pipeline
- Add database for patient records
- Add model versioning

---

## Author

**Shaik Yaseen**  
Machine Learning & AI Developer