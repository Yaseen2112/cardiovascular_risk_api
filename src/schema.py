from pydantic import BaseModel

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