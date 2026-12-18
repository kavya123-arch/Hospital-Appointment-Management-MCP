
from mcp.server.fastmcp import FastMCP
import requests

mcp = FastMCP("Hospital Appointment Assistant")

API_URL = "http://127.0.0.1:8000"


@mcp.tool()
def get_all_doctors():
    """Get all registered doctors."""
    response = requests.get(f"{API_URL}/doctors")
    return response.json()


@mcp.tool()
def search_doctors(specialization: str):
    """Find doctors by specialization."""
    response = requests.get(
        f"{API_URL}/doctors/specialization/{specialization}"
    )
    return response.json()


@mcp.tool()
def add_doctor(doctor_id: int, name: str, specialization: str):
    """Register a new doctor."""
    data = {
        "doctor_id": doctor_id,
        "name": name,
        "specialization": specialization
    }
    response = requests.post(f"{API_URL}/doctors", json=data)
    return response.json()


@mcp.tool()
def get_all_appointments():
    """Get all appointments."""
    response = requests.get(f"{API_URL}/appointments")
    return response.json()


@mcp.tool()
def book_appointment(
    appointment_id: int,
    patient_name: str,
    doctor_id: int,
    appointment_date: str
):
    """Book a hospital appointment."""
    data = {
        "appointment_id": appointment_id,
        "patient_name": patient_name,
        "doctor_id": doctor_id,
        "appointment_date": appointment_date
    }
    response = requests.post(f"{API_URL}/appointments", json=data)
    return response.json()


@mcp.tool()
def update_appointment(
    appointment_id: int,
    patient_name: str,
    doctor_id: int,
    appointment_date: str
):
    """Update an existing appointment."""
    data = {
        "appointment_id": appointment_id,
        "patient_name": patient_name,
        "doctor_id": doctor_id,
        "appointment_date": appointment_date
    }
    response = requests.put(
        f"{API_URL}/appointments/{appointment_id}",
        json=data
    )
    return response.json()


@mcp.tool()
def cancel_appointment(appointment_id: int):
    """Cancel an appointment."""
    response = requests.delete(
        f"{API_URL}/appointments/{appointment_id}"
    )
    return response.json()


if __name__ == "__main__":
    mcp.run(transport="stdio")
