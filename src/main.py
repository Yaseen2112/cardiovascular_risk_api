from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .predict import predict_risk
from .report_generator import generate_report

app = FastAPI(title="Cardiovascular Risk Analysis API")


class PatientData(BaseModel):

    patient_id: str
    name: str
    gender: str

    age: int
    sex: int
    cp: int
    trestbps: int
    chol: int
    fbs: int
    restecg: int
    thalach: int
    exang: int
    oldpeak: float
    slope: int
    ca: int
    thal: int


@app.get("/")
def home():
    return {"message": "Cardiovascular Risk Analysis API Running"}


@app.post("/analyze")
def analyze(data: PatientData):

    prediction = predict_risk(data.dict())

    filename = generate_report(data.dict(), prediction)

    return FileResponse(
        filename,
        media_type="application/pdf",
        filename=filename
    )