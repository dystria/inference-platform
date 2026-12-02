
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
- Automatic default parameter handling
- Modular API routing with APIRouter
- Separation of routing and business logic
- Simulated text inference
- Unit and integration testing
- Automated CI with GitHub Actions

## Local Development

Install dependencies:

    python -m pip install -r requirements.txt

Start the application:

    uvicorn app.main:app --reload

Run automated tests:

    python -m pytest -v

## Project Status

Under active development.
