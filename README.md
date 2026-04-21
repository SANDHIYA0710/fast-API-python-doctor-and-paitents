# FastAPI Doctor & Patient Management API

## Overview

This project is a simple REST API built using FastAPI to manage Doctors and Patients. It demonstrates clean API design, input validation, and proper error handling.

---

## Features

* Create and manage Doctors
* Create and manage Patients
* Input validation using Pydantic
* Error handling using HTTPException
* Interactive API documentation using Swagger UI

---

## Tech Stack

* Python 3.9+
* FastAPI
* Pydantic
* Uvicorn
* In-memory storage (Python list)

---

## Project Structure

```
fastapi-doctor-patient/
│
├── main.py          # Main FastAPI application
├── models.py        # Pydantic models
├── database.py      # In-memory database
├── README.md        # Project documentation
```

---

## Setup Instructions

### 1. Clone the repository

```
git clone <your-repo-link>
cd fastapi-doctor-patient
```

### 2. Install dependencies

```
pip install fastapi uvicorn
```

### 3. Run the server

```
uvicorn main:app --reload
```

### 4. Open API Docs

```
http://127.0.0.1:8000/docs
```

---

## API Endpoints

### Doctor APIs

| Method | Endpoint             | Description      |
| ------ | -------------------- | ---------------- |
| POST   | /doctors             | Create a doctor  |
| GET    | /doctors             | List doctors     |
| GET    | /doctors/{doctor_id} | Get doctor by ID |

#### Sample Doctor JSON

```
{
  "name": "Dr. John",
  "specialization": "Cardiologist",
  "email": "john@example.com",
  "is_active": true
}
```

---

### Patient APIs

| Method | Endpoint  | Description      |
| ------ | --------- | ---------------- |
| POST   | /patients | Create a patient |
| GET    | /patients | List patients    |

#### Sample Patient JSON

```
{
  "name": "Alice",
  "age": 25,
  "phone": "9876543210"
}
```

---

## Validation Rules

* Email must be a valid format
* Age must be greater than 0
* Required fields cannot be empty

---

## Error Handling

* 404: Doctor not found
* 422: Validation error

---

## Screenshots

Include the following in submission:

* POST /doctors
* GET /doctors
* GET /doctors/{doctor_id}
* POST /patients
* GET /patients
* Validation error example

---

## Notes

This project uses in-memory storage, so data will be lost when the server restarts.
