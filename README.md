# Cardiovascular Risk Prediction API

A production-ready Machine Learning API that predicts cardiovascular disease risk and generates automated patient reports.

The application is built using FastAPI and deployed on the cloud using Docker and Render.

---

## Live API

https://cardiovascular-risk-api.onrender.com/docs

---

## Project Overview

Cardiovascular diseases are one of the leading causes of death globally.  
This project provides an automated system that predicts cardiovascular risk using clinical patient data and generates a structured medical report.

The system exposes a REST API for real-time predictions.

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

Python  
FastAPI  
Scikit-learn  
Docker  
Render Cloud  
Pandas  
NumPy

---

## System Architecture

User / Client  
↓  
FastAPI REST API  
↓  
Data Validation (Pydantic)  
↓  
Preprocessing Pipeline  
↓  
Machine Learning Model  
↓  
Risk Prediction  
↓  
PDF Report Generator  
↓  
Docker Container  
↓  
Render Cloud Deployment

---

## API Endpoint

### POST /predict

Predict cardiovascular disease risk.

Example Request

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

Example Response
{
 "prediction": "High Risk",
 "risk_score": 0.82
}

Model Training

The machine learning model was trained using the UCI Heart Disease dataset.

Steps involved:

Data Cleaning

Feature Engineering

Feature Scaling

Model Training using Random Forest Classifier

Model Serialization using Pickle

Artifacts Generated:

models/model.pkl
models/scaler.pkl

Running Locally

Clone the repository

git clone https://github.com/Yaseen2112/cardiovascular-risk-api

Install dependencies

pip install -r requirements.txt

Run the application

uvicorn main:app --reload

Open

http://127.0.0.1:8000/docs

Deployment

The application is containerized using Docker and deployed on Render cloud platform.

Future Improvements

Add authentication
Add model monitoring
Add CI/CD pipeline
Add database for patient records

Author

Shaik Yaseen
Machine Learning & AI Developer