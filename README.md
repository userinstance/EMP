
# EMP — Examination & Slot Booking Management System

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-Web%20Framework-000000?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-ORM-D71F00)](https://www.sqlalchemy.org/)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-5-7952B3?logo=bootstrap&logoColor=white)](https://getbootstrap.com/)
[![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white)](https://www.sqlite.org/)

EMP is a role-based examination lifecycle and slot-booking management web application built with **Flask**, **Flask-SQLAlchemy**, **Flask-Login**, and **Bootstrap 5**. It coordinates administrative setup, examiner scheduling and rubric-based grading, and student slot booking and result retrieval inside a single relational workflow.

---

## Table of Contents

- [Key Capabilities](#key-capabilities)
- [Role Workflows](#role-workflows)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Default Admin Account & Security Notes](#default-admin-account--security-notes)
- [Planned Improvements](#planned-improvements)

---

## Key Capabilities

- **Strict Role-Based Access Control (RBAC):** Separate workflows and permissions for Administrators, Examiners, and Students.
- **Rubric & Weightage Validation:** Enforces alignment between rubric marks and examination maximum marks, as well as a 100% total weightage before publication.
- **Window-Governed Lifecycle:** Controls slot creation windows, student booking deadlines, rescheduling, and cancellation rules.
- **Booking Integrity:** Guards against duplicate bookings and overbooking while allowing administrative rescheduling across available slots.
- **Audit-Friendly Grading:** Links student evaluations directly to exam rubrics, marks, and examiner remarks.

---

## Role Workflows

### Administrator (Superuser)
- **Bootstrap Provisioning:** Automatically seeded on first run; public admin registration is disabled.
- **System Telemetry:** Tracks active courses, examinations, students, examiners, created slots, and active bookings.
- **Identity & Access Management:** Approves or rejects pending examiner signups; blocks, unblocks, or deletes user accounts.
- **Curriculum & Exam Governance:** Creates, edits, and archives courses; creates, edits, deletes, and publishes examinations with rubric validation.
- **Scheduling & Assignments:** Opens or closes slot creation and booking windows, reassigns examiners, and reschedules student bookings.
- **Global Search & Oversight:** Searches users, examinations, and bookings by name or ID, with full visibility into slots and bookings.

### Examiner
- **Moderated Onboarding:** Self-registers in a `pending` state until approved by an Administrator.
- **Workload Overview:** Summarizes assigned examinations, created slots, booked students, and pending evaluations.
- **Slot Scheduling:** Creates slots within allowed windows (with end times derived from exam duration); edits or removes slots prior to student bookings.
- **Rubric Evaluation:** Reviews booked rosters for owned slots, scores students against rubrics, and records marks and remarks.

### Student
- **Immediate Onboarding:** Self-registers with an `active` account status.
- **Exam Readiness Overview:** Displays open examinations, available slots, active bookings, upcoming schedules, and published results.
- **Discovery & Reservations:** Searches published exams by title, course name, or course code; books open slots and cancels before the booking deadline.
- **Results & Profile:** Views published marks and examiner remarks, and maintains profile details.

---

## Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Backend** | Python, Flask, Flask-SQLAlchemy, Flask-Login, Werkzeug Security |
| **Database** | SQLite (`emp.db`, auto-generated on initial run) |
| **Frontend** | HTML5, Jinja2, Bootstrap 5 (CDN) |

---

## Project Structure

```text
EMP/
├── app.py                        # Application factory/entry point, auth & domain routes
├── models.py                     # SQLAlchemy ORM models & relationships
├── emp.db                        # SQLite database (created on first run)
└── templates/
    ├── base.html                   # Shared layout & navigation shell
    ├── login.html                  # Authentication view
    ├── signup.html                 # Role-aware registration view
    ├── admin_dashboard.html
    ├── add_course.html
    ├── edit_course.html
    ├── add_examination.html
    ├── edit_examination.html
    ├── manage_rubrics.html
    ├── edit_rubrics.html
    ├── reschedule_booking.html
    ├── examiner_dashboard.html
    ├── add_slots.html
    ├── edit_slot.html
    ├── examiner_students.html
    ├── evaluate_student.html
    ├── student_dashboard.html
    ├── student_examinations.html
    ├── student_bookings.html
    ├── student_results.html
    └── edit_profile.html

```

---

## Getting Started
Prerequisites
 * Python 3.x with pip
Installation & Run
 * Clone or download the repository and open a terminal in the project root:
   cd EMP

 * Install dependencies:
   pip install flask flask-sqlalchemy flask-login

 * Start the application:
   python app.py

 * Open in your browser:
   [http://127.0.0.1:5000](http://127.0.0.1:5000)

Default Admin Account & Security Notes
On first startup, app.py provisions a default administrator account:
 * Username: admin
 * Password: admin123
> Security Recommendation: Change the default administrator password immediately after first login, and externalize SECRET_KEY and database configuration via environment variables before any non-local deployment.
> 
Planned Improvements
 * Automated unit and integration tests for booking concurrency, rubric validation, and RBAC guards.
 * Environment-based configuration (python-dotenv) and migration tooling (e.g., Flask-Migrate).
 * CSV/PDF export support for examination rosters and published results.

---

