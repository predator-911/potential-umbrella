# Credit Approval System – Backend

A production-ready backend system for evaluating customer creditworthiness and processing loan approvals.  
Built using **Django 4**, **Django REST Framework**, **PostgreSQL**, and **Docker**, following clean architecture and real-world financial rules.

This project was developed as part of a **backend internship assignment** to demonstrate proficiency in:
- REST API design
- Database modeling
- Business rule implementation
- Financial calculations
- Dockerized deployments

---

## 🚀 Features

- Customer registration with auto-calculated credit limits
- Credit score calculation based on historical loan data
- Loan eligibility checking with interest rate correction
- Loan creation with EMI calculation (compound interest)
- View loan and customer details
- Fully dockerized setup (single command run)

---

## 🧱 Tech Stack

- **Python 3.10+**
- **Django 4+**
- **Django REST Framework**
- **PostgreSQL**
- **Docker & Docker Compose**
- **Gunicorn**

---

## 📁 Project Structure

credit_approval_system/
├── config/ # Django & Celery configuration
├── core/ # Business logic and APIs
│ ├── models.py # Customer & Loan models
│ ├── serializers.py # DRF serializers
│ ├── views.py # API views
│ ├── urls.py # API routes
│ └── services/ # Credit score, EMI, eligibility logic
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── manage.py
└── README.md


---

## 🧮 Business Logic Overview

### Approved Credit Limit
approved_limit = 36 × monthly_salary
(rounded to the nearest lakh)


---

### EMI Calculation (Compound Interest)

EMI = P × r × (1+r)^n / ((1+r)^n − 1)

Where:
P = loan amount
r = annual_interest_rate / (12 × 100)
n = tenure in months


---

### Credit Score (Out of 100)

Calculated using:
1. Past loans paid on time
2. Number of loans taken
3. Loan activity in the current year
4. Total loan approved volume

#### Special Rules
- If total current loans > approved limit → **Credit score = 0**
- If sum of all EMIs > 50% of monthly salary → **Loan rejected**

---

### Loan Approval Rules

| Credit Score | Decision |
|-------------|---------|
| > 50 | Loan approved |
| 30–50 | Approved only if interest ≥ 12% |
| 10–30 | Approved only if interest ≥ 16% |
| < 10 | Loan rejected |

If the requested interest rate does not meet the slab requirement, the **corrected interest rate** is returned in the response.

---

## 🔌 API Endpoints

### 1️⃣ Register Customer
**POST** `/api/register`

```json
{
  "first_name": "John",
  "last_name": "Doe",
  "age": 30,
  "monthly_income": 50000,
  "phone_number": 9876543210
}
2️⃣ Check Loan Eligibility
POST /api/check-eligibility

{
  "customer_id": 1,
  "loan_amount": 200000,
  "interest_rate": 10,
  "tenure": 24
}
3️⃣ Create Loan
POST /api/create-loan

{
  "customer_id": 1,
  "loan_amount": 200000,
  "interest_rate": 12,
  "tenure": 24
}
4️⃣ View Loan by ID
GET /api/view-loan/{loan_id}

5️⃣ View All Loans of a Customer
GET /api/view-loans/{customer_id}

🐳 Running the Project (Docker)
Prerequisites
Docker

Docker Compose

Run
docker-compose up --build
The API will be available at:

http://localhost:8000/api/
