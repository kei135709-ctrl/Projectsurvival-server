
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
import uuid

app = FastAPI()

players = {}

@app.get("/")
def home():
    return {"message": "Project Survival Server is running!"}


@app.websocket("/ws")
async def multiplayer(websocket: WebSocket):
    await websocket.accept()

    player_id = str(uuid.uuid4())

    players[player_id] = {
        "x": 300,
        "y": 300
    }

    print("Player connected:", player_id)

    try:
        while True:
            data = await websocket.receive_json()

            players[player_id] = {
                "x": data["x"],
                "y": data["y"]
            }

            await websocket.send_json({
                "type": "players",
                "players": players
            })

    except WebSocketDisconnect:
        del players[player_id]
        print("Player disconnected:", player_id)
