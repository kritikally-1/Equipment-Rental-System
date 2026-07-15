# Equipment Rental System

## Table of Contents

- Introduction
- Features
- Technologies Used
- Installation
- API Documentation

---

# Introduction

The **Equipment Rental System** is a web-based platform that allows equipment owners to list their equipment for rent while customers can browse available equipment, create rental requests, and provide ratings after successful rentals.

The application follows a three-role architecture consisting of **Admin**, **Equipment Owners**, and **Customers**. The Admin manages users and equipment, verifies equipment owners before they can list equipment, and monitors overall platform activity.

---

# Features

## Admin

- Secure admin login
- Dashboard with application statistics
- Manage Customers
- Manage Equipment Owners
- Verify/Approve Equipment Owners
- Reject Equipment Owner registrations
- Block/Unblock Customers and Equipment Owners
- View all Equipment
- Delete inappropriate Equipment listings
- Search Customers, Equipment Owners, and Equipment
- Monitor all Rental Requests

## Equipment Owner

- Register and Login
- Create and update Equipment Owner profile
- Wait for Admin verification before accessing platform features
- Add Equipment
- Update Equipment
- Delete Equipment
- Change Equipment availability
- View Rental Requests
- Accept or Reject Rental Requests
- Mark Equipment as Picked Up
- Mark Equipment as Returned
- View Rental History

## Customer

- Register and Login
- Create and update Customer profile
- Search Equipment by Name
- Search Equipment by Category
- Search Equipment by Location/Pincode
- Create Rental Requests
- Cancel pending Rental Requests
- Close completed Rental Requests
- View Rental History
- Submit ratings and reviews after rental completion

## Equipment Management

- Add Equipment
- Update Equipment
- Delete Equipment
- Change Equipment Availability
- View Available Equipment

## Rental Request Workflow

- Customer creates a Rental Request
- Equipment Owner accepts or rejects the request
- Equipment is handed over to the Customer
- Equipment is returned
- Customer closes the Rental Request
- Customer submits rating and review

---

# Technologies Used

## Backend

- Flask
- Flask-RESTful
- Flask-SQLAlchemy
- Flask-Security
- Flask-CORS

## Frontend

- Vue.js 3
- Pinia
- Vue Router
- Bootstrap 5

## Database

- SQLite

## Authentication

- Flask-Security Authentication Tokens
- Role-Based Access Control

---

# Installation

## Clone the Repository

```bash
git clone https://github.com/your-username/Equipment-Rental-System.git

cd Equipment-Rental-System
```

## Backend Setup

Navigate to the backend folder.

```bash
cd backend
```

Create a virtual environment.

```bash
python -m venv venv
```

Activate the virtual environment.

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install the required packages.

```bash
pip install -r requirements.txt
```

Run the Flask backend.

```bash
python app.py
```

The backend will start on:

```
http://127.0.0.1:5000
```

---

## Frontend Setup

Open another terminal.

Navigate to the frontend folder.

```bash
cd frontend
```

Install Node dependencies.

```bash
npm install
```

Run the Vue development server.

```bash
npm run dev
```

The frontend will be available at:

```
http://localhost:5173
```

---

# Default Admin Credentials

```
Email:
admin@gmail.com

Password:
adminhello
```

---

# API Documentation

## Authentication APIs

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | `/api/register` | Register Customer or Equipment Owner |
| POST | `/api/login` | Login |
| POST | `/api/logout` | Logout |
| POST | `/api/check_email` | Check Email Availability |

---

## Admin APIs

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/api/admin/stats` | Dashboard Statistics |

---

## Customer APIs

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/api/customers` | Get Customers |
| GET | `/api/customers/<id>` | Get Customer |
| POST | `/api/customers` | Create Customer Profile |
| PUT | `/api/customers/<id>` | Update Customer |
| DELETE | `/api/customers/<id>` | Delete Customer |
| GET | `/api/customer/me` | Logged-in Customer Profile |

---

## Equipment Owner APIs

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/api/equipment_owners` | Get Equipment Owners |
| GET | `/api/equipment_owners/<id>` | Get Equipment Owner |
| POST | `/api/equipment_owners` | Create Equipment Owner Profile |
| PUT | `/api/equipment_owners/<id>` | Update Equipment Owner |
| DELETE | `/api/equipment_owners/<id>` | Delete Equipment Owner |
| GET | `/api/equipment_owner/me` | Logged-in Equipment Owner Profile |

---

## Equipment APIs

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/api/equipment` | Get Equipment |
| GET | `/api/equipment/<id>` | Get Equipment |
| POST | `/api/equipment` | Create Equipment |
| PUT | `/api/equipment/<id>` | Update Equipment |
| DELETE | `/api/equipment/<id>` | Delete Equipment |

---

## Rental Request APIs

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/api/rental_requests` | Get Rental Requests |
| GET | `/api/rental_requests/<id>` | Get Rental Request |
| POST | `/api/rental_requests` | Create Rental Request |
| PUT | `/api/rental_requests/<id>` | Update Rental Request |
| DELETE | `/api/rental_requests/<id>` | Delete Rental Request |

---

# Project Structure

```
Equipment-Rental-System
│
├── backend
│   ├── app.py
│   ├── controllers
│   │   ├── authentication_api.py
│   │   ├── crud_apis.py
│   │   ├── models.py
│   │   ├── database.py
│   │   ├── config.py
│   │   └── user_datastore.py
│   └── requirements.txt
│
├── frontend
│   ├── src
│   │   ├── components
│   │   ├── stores
│   │   ├── views
│   │   ├── router
│   │   └── App.vue
│   └── package.json
│
└── README.md
```