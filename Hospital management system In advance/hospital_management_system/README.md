# Hospital Management System

A Django-based Hospital Management System designed to manage **Admin, Doctors, Patients, Appointments, Admissions, Medical Records, Prescriptions, Billing, Rooms, Pharmacy, and an AI Chatbot Assistant**.

## 📁 Project Structure

```text
hospital_management_system/
│
├── manage.py
├── requirements.txt
├── README.md
├── db.sqlite3
│
├── hospital_management_system/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── accounts/
│   ├── migrations/
│   ├── templates/accounts/
│   │   ├── login.html
│   │   ├── signup.html
│   │   └── profile.html
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── admin_panel/
│   ├── migrations/
│   ├── templates/admin_panel/
│   │   ├── dashboard.html
│   │   ├── doctors.html
│   │   ├── patients.html
│   │   ├── appointments.html
│   │   ├── admissions.html
│   │   ├── rooms.html
│   │   ├── billing.html
│   │   └── reports.html
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── doctors/
│   ├── migrations/
│   ├── templates/doctors/
│   │   ├── dashboard.html
│   │   ├── apply.html
│   │   ├── profile.html
│   │   ├── patients.html
│   │   ├── appointments.html
│   │   ├── medical_records.html
│   │   └── prescriptions.html
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── patients/
│   ├── migrations/
│   ├── templates/patients/
│   │   ├── dashboard.html
│   │   ├── profile.html
│   │   ├── doctors.html
│   │   ├── appointments.html
│   │   ├── book_appointment.html
│   │   ├── medical_records.html
│   │   ├── admission.html
│   │   ├── invoice.html
│   │   └── discharge.html
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── appointments/
│   ├── migrations/
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── admissions/
│   ├── migrations/
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── medical_records/
│   ├── migrations/
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── prescriptions/
│   ├── migrations/
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── billing/
│   ├── migrations/
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── rooms/
│   ├── migrations/
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── pharmacy/
│   ├── migrations/
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── chatbot/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── services.py
│   └── prompts.py
│
├── api/
│   ├── migrations/
│   ├── serializers.py
│   ├── urls.py
│   └── views.py
│
├── templates/
│   ├── base.html
│   ├── home.html
│   ├── navbar.html
│   ├── footer.html
│   └── 404.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   ├── main.js
│   │   ├── dashboard.js
│   │   └── chatbot.js
│   └── images/
│       ├── hospital.jpg
│       ├── logo.png
│       └── doctors/
│
└── media/
    ├── medical_reports/
    ├── prescriptions/
    └── profile_images/
```

## 📌 Main Modules

### 1. Accounts

Handles authentication and user profiles.

* User Signup
* User Login
* Logout
* Profile management
* Role-based access

### 2. Admin Panel

Provides complete hospital administration.

* Admin Dashboard
* Doctor management
* Patient management
* Appointment management
* Admission management
* Room management
* Billing management
* Reports

### 3. Doctors

Provides functionality for doctors.

* Doctor registration/application
* Doctor profile
* Doctor dashboard
* View assigned patients
* Manage appointments
* Medical records
* Prescriptions

### 4. Patients

Provides patient-side functionality.

* Patient dashboard
* Patient profile
* View doctors
* Book appointments
* View appointments
* View medical records
* Admission information
* Invoice
* Discharge information

### 5. Appointments

Manages doctor-patient appointments.

* Book appointment
* View appointment
* Approve/reject appointment
* Cancel appointment
* Appointment status

### 6. Admissions

Manages patient hospital admissions.

* Admit patient
* Admission details
* Room allocation
* Admission status
* Discharge management

### 7. Medical Records

Stores patient medical information.

* Diagnosis
* Symptoms
* Doctor notes
* Test results
* Medical history
* Medical reports

### 8. Prescriptions

Manages prescriptions created by doctors.

* Medicine details
* Dosage
* Duration
* Instructions
* Prescription history

### 9. Billing

Handles hospital billing.

* Consultation charges
* Room charges
* Medicine charges
* Treatment charges
* Generate invoice
* Payment status

### 10. Rooms

Manages hospital rooms and beds.

* Room availability
* Room type
* Bed allocation
* Occupied/vacant status

### 11. Pharmacy

Manages medicines.

* Medicine inventory
* Stock management
* Medicine availability
* Prescription-based medicine management

### 12. AI Chatbot Assistant

The `chatbot/` application provides an AI-powered assistant.

Possible features:

* Patient FAQ assistance
* Appointment-related guidance
* Hospital service information
* Doctor/department information
* Basic symptom guidance
* Navigation assistance
* Help with hospital procedures

> **Important:** The chatbot should not replace a qualified doctor or provide definitive medical diagnoses.

### 13. API

Provides backend APIs for communication between the Django backend and frontend/mobile applications.

* Serializers
* API views
* API URLs
* JSON responses

## 🎨 Frontend

The project uses Django Templates with:

* HTML5
* CSS3
* JavaScript
* Responsive UI
* Reusable base templates
* Navbar and footer components

Static files are organized inside:

```text
static/
├── css/
├── js/
└── images/
```

## 🗄️ Database

The development version uses:

```text
db.sqlite3
```

Django ORM is used to interact with the database.

The project can later be migrated to databases such as:

* PostgreSQL
* MySQL

## 🔐 Security

The system should implement:

* Django authentication
* Role-based authorization
* CSRF protection
* Password hashing
* Login protection
* Permission-based access
* Secure file uploads
* Input validation

## 🔄 Basic System Workflow

```text
                    Hospital Management System
                              │
          ┌───────────────────┼───────────────────┐
          │                   │                   │
        Admin              Doctor              Patient
          │                   │                   │
     ┌────┴────┐         ┌────┴────┐        ┌─────┴─────┐
     │         │         │         │        │           │
  Manage   Reports    Patients  Medical   Appointment  Records
  Doctors             Records   Records      │
     │                   │         │           │
     └───────────────────┼─────────┼───────────┘
                         │
                 Appointments
                         │
                    Admissions
                         │
                  Rooms / Beds
                         │
                      Billing
                         │
                     Pharmacy
                         │
                   AI Chatbot
```

## 🚀 Installation

### 1. Clone the project

```bash
git clone <your-github-repository-url>
cd hospital_management_system
```

### 2. Create virtual environment

```bash
python -m venv .venv
```

### 3. Activate virtual environment

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux/macOS:**

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create admin/superuser

```bash
python manage.py createsuperuser
```

### 7. Start the development server

```bash
python manage.py runserver
```

Open the application at:

```text
http://127.0.0.1:8000/
```

## 🧪 Development Commands

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
python manage.py createsuperuser
python manage.py shell
```

## 📦 Technologies Used

```text
Frontend  → HTML, CSS, JavaScript
Backend   → Python, Django
Database  → SQLite
API       → Django REST Framework
AI        → AI Chatbot Integration
Version   → Git & GitHub
```

## 🎯 Project Goals

The main goal of this project is to create a centralized hospital management platform where:

* Admins can manage hospital operations.
* Doctors can manage patients and medical information.
* Patients can book appointments and access their records.
* Hospital admissions and rooms can be managed digitally.
* Billing and prescriptions can be tracked.
* Pharmacy inventory can be managed.
* An AI chatbot can assist users with common hospital-related queries.

## 💼 Placement Value

This project demonstrates practical knowledge of:

* Django
* Python
* Django ORM
* CRUD operations
* Authentication
* Role-based authorization
* Database relationships
* REST APIs
* JavaScript
* File handling
* AI integration
* Git/GitHub
* Real-world project architecture

The project can therefore be presented as a **full-stack Django project with AI integration** during placement interviews.
