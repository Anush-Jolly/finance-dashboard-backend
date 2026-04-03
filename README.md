# 💰 Finance Dashboard Backend API

## 📌 Project Overview

This project is a backend system for a Finance Dashboard application built using FastAPI and MySQL.

The system allows users to manage financial records (income and expenses), perform analytics, and enforce role-based access control.

The implementation focuses on clean architecture, logical design, proper validation, and maintainability.

---

## 🚀 Features

### 👤 User Management

* Create users with roles (Admin, Analyst, Viewer)
* Role-based access control
* Input validation and duplicate email checking

### 💰 Financial Records

* Create, Read, Update, Delete (CRUD) operations
* Fields: amount, type (income/expense), category, date, notes
* Filtering by type and category
* Pagination support

### 📊 Dashboard Analytics

* Total income
* Total expense
* Net balance
* Category-wise breakdown
* Recent transactions

### 🔐 Access Control

* Admin → Full access
* Analyst → Read + analytics
* Viewer → Read-only

---

## 🛠️ Tech Stack

* Backend Framework: FastAPI
* Language: Python
* Database: MySQL (via XAMPP)
* ORM: SQLAlchemy
* Validation: Pydantic

---

## ⚙️ Setup Instructions

### 1️ Clone the Repository

```bash
git clone <your-repo-link>
cd finance-backend
```

---

### 2️ Create Virtual Environment

```bash
python -m venv venv
```

Activate it:

```bash
venv\Scripts\activate
```

---

### 3️ Install Dependencies

```bash
pip install fastapi uvicorn sqlalchemy pymysql python-dotenv
```

---

### 4️ Setup MySQL Database

* Open XAMPP
* Start MySQL
* Go to phpMyAdmin
* Create database:

```
finance_dashboard
```

---

### 5️ Configure Database Connection

In `app/database.py`:

```python
DATABASE_URL = "mysql+pymysql://root:@localhost/finance_dashboard"
```

---

### 6️ Run the Server

```bash
uvicorn app.main:app --reload
```

---

### 7️ Access API Docs

Open:

```
http://127.0.0.1:8000/docs
```

---

##  API Endpoints

### Users

| Method | Endpoint | Description | Access |
| ------ | -------- | ----------- | ------ |
| POST   | /users   | Create user | Admin  |

---

### Records

| Method | Endpoint      | Description                           | Access |
| ------ | ------------- | ------------------------------------- | ------ |
| POST   | /records      | Create record                         | Admin  |
| GET    | /records      | Get all records (filters, pagination) | All    |
| PUT    | /records/{id} | Update record                         | Admin  |
| DELETE | /records/{id} | Delete record                         | Admin  |

---

### Dashboard

| Method | Endpoint                      | Description              | Access         |
| ------ | ----------------------------- | ------------------------ | -------------- |
| GET    | /dashboard/summary            | Income, expense, balance | All            |
| GET    | /dashboard/category-breakdown | Category totals          | Admin, Analyst |
| GET    | /dashboard/recent             | Recent transactions      | All            |

---

## Authentication Method

This project uses a simplified header-based authentication approach.

Each request must include:

```
x-role: admin / analyst / viewer
```

This approach was chosen to keep the focus on backend logic and role-based access control.

---

## Validation & Error Handling

The application includes:

* Input validation using Pydantic
* Proper HTTP status codes
* Meaningful error messages

### Examples:

* 400 → Duplicate email
* 403 → Unauthorized access
* 404 → Resource not found
* 422 → Validation error

---

## Design Decisions

* Used FastAPI for clean API design and validation
* Used SQLAlchemy for ORM-based database interaction
* Used MySQL for persistent storage
* Used role-based dependency injection for access control
* Kept authentication simple (header-based) for clarity

---

## Assumptions & Trade-offs

* Passwords are stored as plain text (for demo purposes only)
* No JWT authentication implemented
* No frontend included (backend-only project)
* Focused on clarity over complexity

---

## Optional Enhancements Implemented

* Pagination in record listing
* Filtering by type and category
* Search support (if implemented)
* Clean JSON responses
* Structured project architecture
* Soft delete implemented using is_active flag
* Deleted records are excluded from queries
* Ensures data is not permanently lost
---

## Testing

All APIs were tested using FastAPI Swagger UI.

### Tested Scenarios:

* Valid and invalid inputs
* Role-based restrictions
* Edge cases (negative amount, duplicate email)
* Record filtering and pagination
* Dashboard calculations

---

## Project Structure

```
app/
 ├── main.py
 ├── database.py
 ├── models/
 ├── schemas/
 ├── routes/
 ├── services/
 └── core/
```

---

## Conclusion

This project demonstrates backend development skills including API design, database modeling, validation, role-based access control, and logical data processing.