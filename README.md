# Hospital Appointment Management System
### AI-Powered Hospital Management using FastAPI, MCP and Claude Desktop

## Project Overview

The Hospital Appointment Management System is a Python-based application that manages doctors and patient appointments through a REST API and AI integration.

The project uses **FastAPI** to provide backend services and **Model Context Protocol (MCP)** to connect the application with **Claude Desktop**.

Users can interact with the system using natural-language requests. Claude can call the available MCP tools to perform supported doctor and appointment management operations.

## Technologies Used

- Python
- FastAPI
- REST API
- Model Context Protocol (MCP)
- Claude Desktop
- Requests
- Pydantic

## Key Features

### Doctor Management
- Register new doctors.
- View all registered doctors.
- Search doctors by specialization.
- Update doctor information.

### Appointment Management
- Book patient appointments.
- View all appointments.
- Update appointment details.
- Cancel appointments.

### AI Integration
- Connect Claude Desktop with the FastAPI application using MCP.
- Execute backend operations through MCP tools.
- Interact with the application using natural-language prompts.

## System Architecture

```text
User
  |
  v
Claude Desktop
  |
  v
MCP Server
  |
  v
FastAPI REST API
  |
  v
Hospital Management System
  |
  v
Doctors and Appointments
```

## Available MCP Tools

| Tool | Description |
|---|---|
| get_all_doctors | Retrieve all doctors |
| search_doctors | Search doctors by specialization |
| add_doctor | Register a doctor |
| update_doctor | Update doctor details |
| get_all_appointments | Retrieve appointments |
| book_appointment | Book an appointment |
| update_appointment | Update appointment details |
| cancel_appointment | Cancel an appointment |

## Project Structure

```text
Hospital-Appointment-Management-MCP/
│
├── main.py
├── mcp_server.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/kavya123-arch/Hospital-Appointment-Management-MCP.git
```

### 2. Navigate to the Project Folder

```bash
cd Hospital-Appointment-Management-MCP
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

### Start the FastAPI Server

```bash
uvicorn main:app --reload
```

The API will be available at:

http://127.0.0.1:8000

### API Documentation

FastAPI provides interactive API documentation through Swagger UI.

http://127.0.0.1:8000/docs

## Claude Desktop Integration

Configure Claude Desktop to launch the MCP server using the Python executable inside the project's virtual environment.

Example MCP configuration:

```json
{
  "mcpServers": {
    "HospitalAppointment": {
      "command": "C:\\path\\to\\Hospital-Appointment-Management-MCP\\venv\\Scripts\\python.exe",
      "args": [
        "C:\\path\\to\\Hospital-Appointment-Management-MCP\\mcp_server.py"
      ]
    }
  }
}
```

Replace the example paths with the actual paths on your computer.

Keep the FastAPI server running while interacting with the MCP tools through Claude Desktop.

## Example Natural-Language Prompts

Users can ask Claude:

- Show me all registered doctors.
- Find doctors specializing in Cardiology.
- Register a new doctor.
- Book an appointment with a doctor.
- Show all patient appointments.
- Update an existing appointment.
- Cancel an appointment.

## Current Limitations

- The application currently uses in-memory storage.
- Data is cleared when the FastAPI application restarts.
- Database persistence and authentication are not implemented.
- This project is a learning prototype and is not intended for handling real patient records.

## Future Enhancements

- Integrate a database such as MySQL.
- Implement user authentication and authorization.
- Add doctor availability and appointment scheduling validation.
- Develop a web-based user interface.
- Add appointment history and reporting.
