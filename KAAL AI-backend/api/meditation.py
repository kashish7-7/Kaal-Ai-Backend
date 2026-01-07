from fastapi import APIRouter
import json, os

router = APIRouter()
DATA_PATH = os.path.join("data", "meditation.json")

@router.get("/meditation")
def get_meditation():
    if not os.path.exists(DATA_PATH): return {"sessions": []}
    with open(DATA_PATH, "r") as f:
        return json.load(f)