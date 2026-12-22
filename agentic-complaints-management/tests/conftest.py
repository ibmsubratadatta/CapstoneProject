import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from backend.app.core.database import Base, SessionLocal
from backend.app.models.complaint import ComplaintModel
from db.seed_data import seed_database

@pytest.fixture(scope="session", autouse=True)
def setup_seed():
    db = SessionLocal()
    count = db.query(ComplaintModel).count()
    db.close()
    if count != 300:
        seed_database(process_all=True)
