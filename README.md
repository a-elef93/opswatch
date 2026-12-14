# OpsWatch

Infrastructure Monitoring & Incident Management Platform.

OpsWatch is a project designed to monitor infrastructure,
track service availability and manage incidents.

## Project Status

Under active development.

## Current Features

- FastAPI backend
- Health check endpoint
- Interactive API documentation

## Technology Stack

- Python
- FastAPI
- Uvicorn

## Getting Started

### Clone the repository

```bash
git clone https://github.com/a-elef93/opswatch.git
cd opswatch
```

### Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Install dependencies

```bash
python -m pip install -r backend/requirements.txt
```

### Run the application

```bash
cd backend
python -m uvicorn app.main:app --reload
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /health | Application health check |

## API Documentation

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Roadmap

- PostgreSQL integration
- Service monitoring
- Incident management
- React dashboard
- Docker and Kubernetes deployment
- CI/CD pipelines
- Cloud infrastructure
- Security monitoring