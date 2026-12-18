
# STEP 1: Import required libraries

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from datetime import date

# STEP 2: Create FastAPI application

app = FastAPI(title="Hospital Appointment Management API")

# STEP 3: Create empty lists

doctors = []
appointments = []

# STEP 4: Check application

@app.get("/")
def home():
    return {"message": "Hospital Appointment Management API is running"}
    return {"message": "Hospital Appointment Management API is running"}

# STEP 5: Create Doctor Model

class Doctor(BaseModel):
    doctor_id: int
    name: str
    specialization: str


# STEP 6: Create Appointment Model

class Appointment(BaseModel):
    appointment_id: int
    patient_name: str
    doctor_id: int
    appointment_date: date

# STEP 7: Add Doctor API

@app.post("/doctors")
def add_doctor(doctor: Doctor):

    # Check duplicate Doctor ID
    for d in doctors:
        if d.doctor_id == doctor.doctor_id:
            raise HTTPException(
                status_code=400,
                detail="Doctor ID already exists"
            )

    # Add doctor to list
    doctors.append(doctor)

    return {
        "message": "Doctor added successfully",
        "doctor": doctor
    }

# STEP 8: View All Doctors API

@app.get("/doctors")
def get_all_doctors():

    return {
        "doctors": doctors
    }

# STEP 9: Search Doctors by Specialization

@app.get("/doctors/specialization/{specialization}")
def search_doctors(specialization: str):

    result = []

    for doctor in doctors:
        if doctor.specialization.lower() == specialization.lower():
            result.append(doctor)

    return {
        "specialization": specialization,
        "doctors": result
    }

# STEP 10: Book Appointment API

@app.post("/appointments")
def book_appointment(appointment: Appointment):

    # Check duplicate Appointment ID
    for a in appointments:
        if a.appointment_id == appointment.appointment_id:
            raise HTTPException(
                status_code=400,
                detail="Appointment ID already exists"
            )

    # Check whether Doctor ID exists
    doctor_exists = False

    for doctor in doctors:
        if doctor.doctor_id == appointment.doctor_id:
            doctor_exists = True
            break

    if not doctor_exists:
        raise HTTPException(
            status_code=404,
            detail="Doctor ID does not exist"
        )

    # Add appointment to list
    appointments.append(appointment)

    return {
        "message": "Appointment booked successfully",
        "appointment": appointment
    }

# STEP 11: View All Appointments API

@app.get("/appointments")
def get_all_appointments():

    return {
        "appointments": appointments
    }

# STEP 12: Update Doctor API

@app.put("/doctors/{doctor_id}")
def update_doctor(doctor_id: int, updated_doctor: Doctor):

    for index, doctor in enumerate(doctors):

        if doctor.doctor_id == doctor_id:

            if updated_doctor.doctor_id != doctor_id:
                raise HTTPException(
                    status_code=400,
                    detail="Doctor ID cannot be changed"
                )

            doctors[index] = updated_doctor

            return {
                "message": "Doctor updated successfully",
                "doctor": updated_doctor
            }

    raise HTTPException(
        status_code=404,
        detail="Doctor not found"
    )

# STEP 13: Update Appointment API

@app.put("/appointments/{appointment_id}")
def update_appointment(appointment_id: int, updated_appointment: Appointment):

    for index, appointment in enumerate(appointments):

        if appointment.appointment_id == appointment_id:

            # Check whether the new Doctor ID exists
            doctor_exists = False

            for doctor in doctors:
                if doctor.doctor_id == updated_appointment.doctor_id:
                    doctor_exists = True
                    break

            if not doctor_exists:
                raise HTTPException(
                    status_code=404,
                    detail="Doctor ID does not exist"
                )

            # Check Appointment ID
            if updated_appointment.appointment_id != appointment_id:
                raise HTTPException(
                    status_code=400,
                    detail="Appointment ID cannot be changed"
                )

            appointments[index] = updated_appointment

            return {
                "message": "Appointment updated successfully",
                "appointment": updated_appointment
            }

    raise HTTPException(
        status_code=404,
        detail="Appointment not found"
    )
@app.delete("/appointments/{appointment_id}")
def cancel_appointment(appointment_id: int):
    for index, appointment in enumerate(appointments):
        if appointment.appointment_id == appointment_id:
            deleted_appointment = appointments.pop(index)
            return {
                "message": "Appointment cancelled successfully",
                "appointment": deleted_appointment
            }

    raise HTTPException(status_code=404, detail="Appointment not found")





