# Placement Portal

A role-based placement management web application that brings students, recruiting companies, and institute administrators together in one platform.

The application provides a central workflow for publishing placement drives, reviewing applications, managing student and company accounts, and monitoring placement activity.

## Contents

- [Features](#features)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Getting Started](#getting-started)
  - [1. Clone or extract the project](#1-clone-or-extract-the-project)
  - [2. Configure and start the backend](#2-configure-and-start-the-backend)
  - [3. Start the frontend](#3-start-the-frontend)
  - [4. Optional background services](#4-optional-background-services)
- [Demo Accounts](#demo-accounts)
- [Application Workflow](#application-workflow)
- [Configuration](#configuration)
- [API Overview](#api-overview)
- [Useful Commands](#useful-commands)
- [Troubleshooting](#troubleshooting)
- [Security Notes](#security-notes)

## Features

### Student
- Register and sign in with a student account.
- Maintain a student profile with academic, contact, and professional-link details.
- View the student dashboard and available approved placement drives.
- Apply to eligible drives before their deadlines.
- Track application statuses.
- Search application details and download application data as a CSV file.

### Company
- Register and sign in with a company account.
- Maintain company and HR contact information.
- Wait for administrator verification before accessing company features.
- Create placement drives with job details, eligibility criteria, required skills, salary, location, and deadline.
- View drives and applications submitted to those drives.
- Update application statuses and download company data as CSV.

### Administrator
- View a dashboard summarizing placement activity.
- View student, company, placement-drive, and application records.
- Verify company accounts.
- Approve or reject placement drives.
- Block or unblock student and company accounts.
- Search records and export reports as CSV.

### Platform
- Role-based access control for Admin, Student, and Company users.
- JWT-based API authentication.
- SQLite by default, configurable through the database URI.
- Optional Redis and Celery integration for background tasks and scheduled reports.
- Email notifications are implemented as best-effort tasks; email sending is suppressed by default in the sample local configuration.

## Technology Stack

| Area | Technologies |
|---|---|
| Frontend | Vue 3, Vite, Vue Router, Pinia, Axios, Chart.js |
| Backend | Python, Flask, Flask-RESTful, Flask-SQLAlchemy |
| Authentication and authorization | Flask-JWT-Extended, Flask-Security |
| Database | SQLite by default; SQLAlchemy-supported databases can be configured |
| Background processing | Celery and Redis |
| Email | Flask-Mail |

## Project Structure

```text
Placement_Portal_Application/
├── Backend/
│   ├── app.py                 # Flask application entry point
│   ├── config.py              # Environment-based configuration
│   ├── controller.py          # Authentication and role-specific API routes
│   ├── model.py               # Database models and relationships
│   ├── helper.py              # Validation, authentication helpers, and exports
│   ├── extension.py           # Flask extensions
│   ├── celery_setup.py        # Celery configuration and schedules
│   ├── task.py                # Background tasks and report generation
│   ├── seed.py                # Demo-data seeding script
│   ├── requirements.txt       # Python dependencies
│   └── .env.example           # Example environment configuration
└── Frontend/
    ├── src/
    │   ├── components/        # Reusable Vue components
    │   ├── router/            # Vue Router configuration
    │   ├── service/           # API service modules
    │   ├── stores/            # Pinia stores
    │   ├── views/             # Home, login, registration, and dashboards
    │   ├── assets/            # Styles, images, and icons
    │   ├── App.vue
    │   └── main.js
    ├── package.json
    └── vite.config.js
```

## Prerequisites

Install the following before running the application:

- **Python 3.11 or newer** (recommended).
- **Node.js 20.19+ or 22.12+**, and npm.
- **Git**, if cloning the repository.
- **Redis**, only if you want to run the optional Celery worker and scheduled tasks.

The backend uses SQLite by default, so a separate database server is not required for a local setup.

## Getting Started

Open separate terminal windows for the backend and frontend. Commands below assume you are in the directory containing this README.

### 1. Clone or extract the project

If you are using Git:

```bash
git clone <repository-url>
cd <repository-folder>/Placement_Portal_Application
```

If you downloaded the ZIP, extract it and open the `Placement_Portal_Application` directory. It contains the `Backend` and `Frontend` folders.

### 2. Configure and start the backend

Move into the backend directory:

```bash
cd Backend
```

Create a virtual environment:

**Windows (PowerShell):**
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the Python dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Create your local environment file by copying `.env.example` to `.env`.

**Windows (PowerShell):**
```powershell
Copy-Item .env.example .env
```

**Linux / macOS:**
```bash
cp .env.example .env
```

Open `.env` and update the secret values before using the application beyond a local demo. The supplied values are development defaults.

Start the Flask API:

```bash
python app.py
```

The backend will be available at:

- API base URL: `http://127.0.0.1:5000`
- Health check: `http://127.0.0.1:5000/api/health`

The application creates the database tables and required roles when the Flask application starts. With the default configuration, the database is an SQLite file managed by the backend.

Keep this terminal running.

### 3. Start the frontend

Open a second terminal and move into the frontend directory:

```bash
cd Frontend
```

Install dependencies:

```bash
npm install
```

Start the Vite development server:

```bash
npm run dev
```

Vite prints the local development URL in the terminal. By default, it is:

```text
http://localhost:5173
```

Open that URL in your browser. The frontend API client uses `http://127.0.0.1:5000` by default. To use a different backend URL, create a `Frontend/.env` file and set:

```env
VITE_API_URL=http://127.0.0.1:5000
```

Restart the Vite development server after changing environment variables.

### 4. Optional background services

The application can run locally without a Redis server or Celery worker. Read-only dashboard/report tasks have a synchronous fallback when a worker is unavailable.

To enable background processing, start Redis first. Make sure `REDIS_URL` in `Backend/.env` points to your Redis instance. The example value is:

```env
REDIS_URL=redis://localhost:6379/0
```

In another terminal, activate the backend virtual environment, move to `Backend`, and start a Celery worker:

```bash
celery -A app.celery worker --loglevel=info
```

To enable the weekly scheduled reports, start Celery Beat in an additional terminal:

```bash
celery -A app.celery beat --loglevel=info
```

The configured schedule runs the administrator, student, and company weekly reports on Monday (UTC). Run only one Beat scheduler for this application to avoid duplicate scheduling.

For local development, email delivery is disabled by default through `MAIL_SUPPRESS_SEND=true`. Configure the mail settings in `Backend/.env` and set `MAIL_SUPPRESS_SEND=false` if you want to test actual email delivery.

## Demo Accounts

The seed script creates sample students, companies, placement drives, and applications. Run it from the `Backend` directory after installing dependencies and configuring the environment:

```bash
python seed.py
```

The script refuses to seed a database that already contains users. To reset the database and recreate the demo data:

```bash
python seed.py --reset
```

**Warning:** `--reset` drops all existing database tables and data. Use it only with a disposable development database.

After seeding, the sample credentials are:

| Role | Email | Password |
|---|---|---|
| Admin | `admin@portal.local` | `Admin@12345` |
| Student | `aarav.mehta@student.local` | `Student@123` |
| Company | `nova.tech@company.local` | `Company@123` |

The admin email and password are read from `ADMIN_EMAIL` and `ADMIN_PASSWORD` in the backend environment. The values above match the supplied `.env.example`. The seed script also creates additional sample student and company accounts using the same role-specific demo passwords shown in `seed.py`.

These credentials are for local demonstration only. Change or remove them before deploying the application.

## Application Workflow

1. A student or company creates an account from the registration page.
2. A student can sign in and explore approved placement drives.
3. A company account must be verified by an administrator before the company can use its protected features.
4. A verified company creates a placement drive. New drives are submitted with a pending status.
5. An administrator reviews the drive and approves or rejects it.
6. Students can apply to approved drives when they meet the CGPA requirement and the application deadline has not passed.
7. Companies review applications and update their statuses.
8. Administrators, students, and companies can view relevant dashboards and download the available CSV reports.

Application statuses used by the backend are `pending`, `shortlist`, `accepted`, and `reject`. Placement-drive statuses are `pending`, `accepted`, and `rejected`.

## Configuration

Backend configuration is loaded from `Backend/.env` by `Backend/config.py`.

| Variable | Purpose |
|---|---|
| `FLASK_DEBUG` | Enables or disables Flask debug mode. |
| `SECRET_KEY` | Flask application secret. |
| `SECURITY_PASSWORD_SALT` | Flask-Security password salt. |
| `JWT_SECRET_KEY` | Secret used to sign JWTs. |
| `JWT_TOKEN_EXPIRES` | JWT expiry duration, in minutes. |
| `SQLALCHEMY_DATABASE_URI` | Database connection URI; defaults to SQLite. |
| `CORS_ORIGINS` | Comma-separated allowed frontend origins. |
| `REDIS_URL` | Redis broker/result-backend URL for Celery. |
| `MAIL_*` | SMTP and sender configuration for email notifications. |
| `MAIL_SUPPRESS_SEND` | Suppresses outgoing email when set to `true`. |
| `ADMIN_EMAIL` | Email for the automatically bootstrapped admin account. |
| `ADMIN_PASSWORD` | Password for the automatically bootstrapped admin account. |
| `ADMIN_NAME` | Display name used for the bootstrap admin configuration. |

Do not commit your real `.env` file or production secrets. Keep `.env.example` populated only with safe placeholders.

## API Overview

The backend exposes REST endpoints on `http://127.0.0.1:5000`.

| Area | Endpoint examples | Purpose |
|---|---|---|
| Authentication | `POST /login`, `POST /register` | Sign in and create student/company accounts |
| Health | `GET /api/health` | Check API/database status and Celery worker availability |
| Admin | `/admin/...`, `/admin-verify/...` | Manage accounts, drives, applications, and reports |
| Company | `/company/...` | Manage company profile, drives, and applications |
| Student | `/student/...` | View drives, apply, track applications, and manage profile |

Most role-specific endpoints require a valid JWT access token. The frontend attaches the stored token to API requests using the `Authorization: Bearer <token>` header. For exact request payloads and response formats, refer to the route implementations in `Backend/controller.py` and the frontend service modules in `Frontend/src/service/`.

## Useful Commands

### Backend

```bash
# Install backend dependencies
pip install -r requirements.txt

# Run the API
python app.py

# Add demo data to an empty database
python seed.py

# Reset and recreate demo data (destructive)
python seed.py --reset

# Run a Celery worker (Redis required)
celery -A app.celery worker --loglevel=info

# Run the scheduled-task service (Redis required)
celery -A app.celery beat --loglevel=info
```

### Frontend

```bash
# Install frontend dependencies
npm install

# Start development server with hot reload
npm run dev

# Create a production build
npm run build

# Preview the production build locally
npm run preview
```

## Troubleshooting

- **Frontend cannot reach the backend:** Confirm that Flask is running on port `5000`, check `VITE_API_URL`, and ensure the frontend origin is included in `CORS_ORIGINS`.
- **Login fails for a demo account:** Run `python seed.py` from `Backend` to create the demo records. Confirm that the account is not blocked and, for company accounts, that the company has been verified.
- **The seed script says the database already contains data:** This is intentional. Use `python seed.py --reset` only if you are comfortable deleting the current database contents.
- **Celery reports that it cannot connect:** Confirm Redis is running and that `REDIS_URL` is correct. Redis/Celery are optional for the basic local application.
- **Email is not sent:** The sample configuration suppresses email. Configure valid SMTP settings and set `MAIL_SUPPRESS_SEND=false` to test delivery.
- **Frontend dependencies fail to install:** Check your Node.js version against the version requirement in `Frontend/package.json`, then try `npm install` again.

## Security Notes

- Replace all development secrets and demo passwords before deployment.
- Disable Flask debug mode in production.
- Use HTTPS in production and configure CORS to allow only trusted frontend origins.
- Do not expose Redis publicly; protect it with appropriate network and authentication controls.
- Configure production email credentials securely and never commit them.
- Review authentication, authorization, validation, and deployment settings before using this project with real student or company data.

---

**Note:** This README documents the project as provided. Deployment to a public production environment may require additional infrastructure, security hardening, and configuration.
