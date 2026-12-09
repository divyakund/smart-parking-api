# SmartPark – Smart Parking & Vehicle Allocation System

A REST API developed using **Python, FastAPI, SQLAlchemy ORM, and MySQL** to manage parking locations, parking slots, vehicles, reservations, and payments.

## Project Overview

SmartPark is a Smart Parking Management System designed to simplify parking operations through REST APIs. It aims to manage users, vehicles, parking spaces, reservations, and payments efficiently.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| SQLAlchemy ORM | Database operations |
| MySQL | Relational database |
| Pydantic | Request data validation |
| Swagger UI | API testing and documentation |
| Uvicorn | ASGI server |

## Project Structure

```text
smart-parking-api/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   └── schemas.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Features

### Currently Implemented

- User registration
- Retrieve all users
- Retrieve a specific user by ID
- Duplicate email validation
- Request validation using Pydantic
- MySQL database connectivity using SQLAlchemy ORM

### Planned Features

- Vehicle registration and management
- Parking location management
- Parking slot management
- Search for available parking slots
- Parking reservation and cancellation
- Prevention of double booking
- Automatic reservation expiry
- Parking fee calculation
- Payment tracking
- Reports and analytics

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/divyakund/smart-parking-api.git
```

```bash
cd smart-parking-api
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure MySQL Database

Create a database in MySQL:

```sql
CREATE DATABASE smart_parking_db;
```

Configure the MySQL connection URL in `app/database.py` with your database username and password.

### 6. Run the Application

```bash
python -m uvicorn app.main:app --reload
```

The application will run at:

`http://127.0.0.1:8000`

## API Documentation

FastAPI automatically generates interactive API documentation.

| Documentation | URL |
|---|---|
| Swagger UI | http://127.0.0.1:8000/docs |
| ReDoc | http://127.0.0.1:8000/redoc |
| OpenAPI JSON | http://127.0.0.1:8000/openapi.json |

## API Endpoints

### General

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |

### User Management

| Method | Endpoint | Description |
|---|---|---|
| POST | `/users` | Register a new user |
| GET | `/users` | Retrieve all users |
| GET | `/users/{user_id}` | Retrieve a user by ID |

## Sample API Request

### Register a User

**Endpoint:** `POST /users`

Request body:

```json
{
    "name": "Karthik",
    "email": "karthik@gmail.com",
    "password": "123456",
    "role": "customer"
}
```

Successful response:

```json
{
    "id": 1,
    "name": "Karthik",
    "email": "karthik@gmail.com",
    "role": "customer"
}
```

**Possible HTTP Status Codes:**

| Status Code | Description |
|---|---|
| 201 | User successfully registered |
| 400 | Email already registered |
| 422 | Request validation error |

## Learning Outcomes

- Developing REST APIs using FastAPI
- Connecting FastAPI with MySQL
- Performing database operations using SQLAlchemy ORM
- Designing relational database models
- Validating API requests using Pydantic
- Understanding HTTP methods and status codes
- Testing APIs using Swagger UI

## Future Enhancements

- Implement remaining CRUD operations.
