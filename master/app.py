from fastapi import FastAPI
from pydantic import BaseModel
import requests

app = FastAPI()

WORKERS = [
    "http://127.0.0.1:8001"
]


current_index = 0


class UserRequest(BaseModel):
    id: int
    query: str


@app.post("/request")
async def handle_request(req: UserRequest):

    global current_index

    worker_url = WORKERS[current_index]

    current_index = (current_index + 1) % len(WORKERS)

    print(f"[Master] Routing Request #{req.id} to {worker_url}")

    response = requests.post(
        f"{worker_url}/process",
        json={
            "id": req.id,
            "query": req.query
        }
    )

    return response.json()


@app.get("/health")
async def health():

    return {
        "master": "alive"
    }