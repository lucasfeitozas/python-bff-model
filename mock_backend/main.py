import uuid
from datetime import datetime, timezone

from fastapi import FastAPI, HTTPException

app = FastAPI(title="mock-backend")

_DB: dict[str, dict] = {}


@app.post("/users", status_code=201)
async def create_user(payload: dict) -> dict:
    user_id = str(uuid.uuid4())
    user = {
        "id": user_id,
        "name": payload["name"],
        "email": payload["email"],
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    _DB[user_id] = user
    return user


@app.get("/users/{user_id}")
async def get_user(user_id: str) -> dict:
    user = _DB.get(user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="user not found")
    return user
