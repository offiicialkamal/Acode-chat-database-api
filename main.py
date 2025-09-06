from fastapi import FastAPI, WebSocket, WebSocketDisconnect

app = FastAPI()

app.get('/')
def home():
    return ""

