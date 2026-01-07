from fastapi import APIRouter
import json, os

router = APIRouter()
DATA_PATH = os.path.join("data", "events.json")

@router.get("/events")
def get_events():
    if not os.path.exists(DATA_PATH): return {"events": []}
    with open(DATA_PATH, "r") as f:
        return json.load(f)