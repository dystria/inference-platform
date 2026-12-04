import pytest
from app.repositories.job_repository import jobs

@pytest.fixture(autouse=True)
def reset_jobs():
    jobs.clear()
    yield
    jobs.clear()