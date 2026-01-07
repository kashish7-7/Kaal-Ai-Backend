from fastapi import APIRouter
import json
import os

router = APIRouter()

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "donate.json")

@router.get("/donate")
def get_donation_info():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data