# QR-Based Digital Attendance Management System

A Flask-based web application that manages student attendance using QR codes.
Students can mark their attendance by scanning a QR code generated for each class session.

## Project Overview

This system allows instructors to generate QR codes for class sessions and lets
students scan those QR codes to record their attendance. The application tracks
who attended which class and when, providing a digital replacement for paper
attendance sheets.

**Current phase:** Phase 1, Step 1 — Development environment setup only.
No database tables, authentication, or application logic have been built yet.

## Required Software

Before you begin, install the following on your computer:

- **Python 3.11 or 3.12** (latest stable)
- **MySQL Server** (version 8.0 recommended)
- **Visual Studio Code** (code editor)
- **Git** (optional, for version control)

## VS Code Extensions

Install these extensions in VS Code for the best development experience:

- **Python** (by Microsoft) — IntelliSense, debugging, and linting for Python
- **Pylance** — Fast type checking and language support for Python
- **Flask Snippets** — Code snippets for Flask development
- **Python Debugger** — Debug Flask applications directly in VS Code

## Virtual Environment Creation

It is recommended to create a virtual environment so project dependencies do not
interfere with your global Python installation.

Open a terminal in the project folder and run:

```powershell
# Create the virtual environment
python -m venv venv

# Activate it (PowerShell)
venv\Scripts\Activate.ps1

# Activate it (Command Prompt)
venv\Scripts\activate.bat
```

You should see `(venv)` appear at the start of your terminal prompt, indicating
the virtual environment is active.

## Package Installation

With the virtual environment activated, install all required packages:

```powershell
pip install -r requirements.txt
```

This installs Flask, Flask-Login, Flask-WTF, Flask-SQLAlchemy, Flask-Migrate,
Flask-Bcrypt, mysqlclient, qrcode, Pillow, python-dotenv, and email-validator.

## Environment Configuration

1. Copy `.env.example` to a new file named `.env`:

   ```powershell
   copy .env.example .env
   ```

2. Open `.env` and replace the placeholder values with your own settings:
   - `SECRET_KEY` — a random secret string for session security
   - `SQLALCHEMY_DATABASE_URI` — your MySQL connection string (username,
     password, host, and database name)

## How to Start the Flask Server

Make sure your virtual environment is activated and your `.env` file is
configured, then run:

```powershell
python run.py
```

Or equivalently:

```powershell
flask run
```

By default, the server will start at `http://127.0.0.1:5000/`. Open that URL
in your browser to see the temporary "Server is running!" page.

## Project Structure

```
digital_attendance/
├── app/
│   ├── __init__.py      # Flask application factory
│   ├── models.py        # Database models (placeholder)
│   ├── routes.py        # URL routes (placeholder)
│   ├── forms.py         # WTForms (placeholder)
│   ├── templates/       # HTML templates (empty)
│   └── static/
│       ├── css/         # Stylesheets (empty)
│       ├── js/          # JavaScript (empty)
│       └── images/      # QR code images (empty)
├── instance/            # Instance-specific config (ignored by git)
├── config.py            # Application configuration
├── run.py               # Entry point to start the server
├── requirements.txt     # Python package dependencies
├── .env.example         # Example environment variables (placeholders)
├── .gitignore           # Git ignore rules
└── README.md            # This file
```

## Next Steps (Phase 1, Step 2+)

- Set up the MySQL database and initialize Flask-SQLAlchemy / Flask-Migrate
- Create database models (Student, Class, Attendance, etc.)
- Add authentication (login, registration, role-based access)
- Implement QR code generation and scanning
- Build attendance tracking views and templates