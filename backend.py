from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

USERS = {}  # user_id -> balance

SPIN_PRICE = 150

@app.post("/spin")
def spin(user_id: int = 0):
    bal = USERS.get(user_id, 0)
    if bal < SPIN_PRICE:
        return {"error": "Not enough Stars"}
    USERS[user_id] -= SPIN_PRICE
    return {"balance": USERS[user_id]}

@app.post("/topup")
def topup(user_id: int, stars: int):
    if stars < 150:
        return {"error": "Minimum 150 Stars"}
    USERS[user_id] = USERS.get(user_id, 0) + stars
    return {"balance": USERS[user_id]}

@app.get("/balance")
def balance(user_id: int):
    return {"balance": USERS.get(user_id, 0)}
