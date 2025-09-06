from fastapi import FastAPI, WebSocket, WebSocketDisconnect

app = FastAPI()

@app.get('/')
def home():
    return "<h1> hello <h1>"

@app.web