from fastapi import FastAPI, HTTPException
import hashlib
import json
import os
from binance import get_prices

app = FastAPI()

USERS_FILE = "users.json"


if not os.path.exists(USERS_FILE):
    with open(USERS_FILE, "w") as f:
        json.dump({}, f)

def hash_password(password: str):
    return hashlib.sha256(password.encode()).hexdigest()

def load_users():
    with open(USERS_FILE, "r") as f:
        return json.load(f)

def save_users(users):
    with open(USERS_FILE, "w") as f:
        json.dump(users, f)

@app.post("/login_or_register")
def login_or_register(username: str, password: str):
    users = load_users()
    hashed = hash_password(password)
    if username in users:
        if users[username] != hashed:
            raise HTTPException(status_code=401, detail="Wrong password")
    else:

        users[username] = hashed
        save_users(users)
    return {"status": "ok"}

@app.get("/prices")
def prices():
    return get_prices()
