from fastapi import FastAPI
import json
import random
from pathlib import Path

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Welcome to GitaVerse API!"}

@app.get("/shloka/today")
def get_daily_shloka():
    with open(Path(__file__).parent / "data/gita_verses.json", encoding="utf-8") as f:
        slokas = json.load(f)["slokas"]
    return random.choice(slokas)