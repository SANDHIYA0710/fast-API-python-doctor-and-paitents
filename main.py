from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr, Field
from typing import List

app = FastAPI()

# In-memory storage
doctors = []
patients = []

# ---------------- MODELS ----------------

class Doctor(BaseModel):
    name: str
    specialization: str
    email: EmailStr
    is_active: bool = True

class Patient(BaseModel):
    name: str
    age: int = Field(..., gt=0)   # age > 0 validation
    phone: str

# ---------------- DOCTOR APIs ----------------

@app.post("/doctors")
def create_doctor(doctor: Doctor):
    doctor_id = len(doctors) + 1
    new_doctor = doctor.model_dump()
    new_doctor["id"] = doctor_id
    doctors.append(new_doctor)
    return {
        "message": "Doctor created successfully",
        "data": new_doctor
    }

@app.get("/doctors")
def get_all_doctors():
    return doctors

@app.get("/doctors/{doctor_id}")
def get_doctor_by_id(doctor_id: int):
    for doctor in doctors:
        if doctor["id"] == doctor_id:
            return doctor
    raise HTTPException(status_code=404, detail="Doctor not found")

# ---------------- PATIENT APIs ----------------

@app.post("/patients")
def create_patient(patient: Patient):
    patient_id = len(patients) + 1
    new_patient = patient.model_dump()
    new_patient["id"] = patient_id
    patients.append(new_patient)
    return {
        "message": "Patient created successfully",
        "data": new_patient
    }

@app.get("/patients")
def get_all_patients():
    return patients