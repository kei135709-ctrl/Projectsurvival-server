

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
import uuid

app = FastAPI()

players = {}
connections = {}


@app.get("/")
def home():
    return {"message": "Project Survival Server is running!"}


async def broadcast_players():

    for client_id, connection in list(connections.items()):

        try:
            await connection.send_json({
                "type": "players",
                "your_id": client_id,
                "players": players
            })

        except Exception:
            pass


@app.websocket("/ws")
async def multiplayer(websocket: WebSocket):

    await websocket.accept()

    player_id = str(uuid.uuid4())

    connections[player_id] = websocket

    players[player_id] = {
        "x": 0.5,
        "y": 0.5
    }

    print("Player connected:", player_id)

    await broadcast_players()

    try:

        while True:

            data = await websocket.receive_json()

            players[player_id] = {
                "x": float(data["x"]),
                "y": float(data["y"])
            }

            await broadcast_players()

    except WebSocketDisconnect:

        print("Player disconnected:", player_id)

    finally:

        connections.pop(player_id, None)
        players.pop(player_id, None)

        await broadcast_players()
