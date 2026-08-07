# DevBoard Email Microservice

An asynchronous email notification microservice built with FastAPI, `aiosmtplib`, Jinja2 templates, and Pydantic.

---

## Requirements & setup

Follow these steps to set up and run the service locally on a new machine.

### 1. Create and activate a virtual environment

```bash
# Create virtual environment
python -m venv venv

# Activate on Linux / macOS
source venv/bin/activate

# Activate on Windows (CMD)
venv\Scripts\activate.bat

# Activate on Windows (PowerShell)
venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

## Environment configuration

### 1. Copy the environment file

```bash
cp .env.example .env
```

### 2. Update `.env`

Configure the required environment variables inside `.env`:

```env
DEVBOARD_AUTH_URL=http://127.0.0.1:8003
FRONTEND_URL=http://localhost:3000
SMTP_USER=your_email@gmail.com
SMTP_PASSWORD=your_app_password
```

## Running the server

Start the application using Uvicorn on port `8004`:

```bash
uvicorn app.main:app --reload --port 8004
```

The API will be accessible at `http://127.0.0.1:8004`.

Interactive API docs (Swagger UI) will be available at `http://127.0.0.1:8004/docs`.

## Health check & verification

You can verify the SMTP connection and service health by hitting the health check endpoint:

```bash
curl http://127.0.0.1:8004/health
```