from fastapi import APIRouter
from db.seed_data import seed_database

router = APIRouter()

@router.post("/reset-and-seed")
def reset_and_seed():
    """Resets the SQLite database and seeds 300 synthetic records with full agent pipeline execution."""
    seed_database(process_all=True)
    return {"status": "SUCCESS", "message": "Database reset and 300 complaints seeded and processed."}
