
# Inference Platform

A backend engineering project focused on building
a scalable and reliable AI inference platform.

## Technology Stack

- Python
- FastAPI
- Pytest
- GitHub Actions

## Current Features

- REST API with FastAPI
- Health check endpoint
- Pydantic request validation
- Modular API routing
- Layered architecture (router, service, repository)
- Simulated text inference
- UUID-based inference job identification
- In-memory job storage
- Job creation, retrieval, listing and deletion
- HTTP exception handling
- Unit and integration testing
- Test isolation using Pytest fixtures
- Automated CI with GitHub Actions

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Root endpoint |
| GET | /health | Health check |
| POST | /inference | Create inference job |
| GET | /inference | List all jobs |
| GET | /inference/{job_id} | Retrieve a job |
| DELETE | /inference/{job_id} | Delete a job |

## Local Development

Install dependencies:

    python -m pip install -r requirements.txt

Start the application:

    uvicorn app.main:app --reload

Run automated tests:

    python -m pytest -v

## Project Status

Under active development.
