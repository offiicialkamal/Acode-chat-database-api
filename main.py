from fastapi import FastAPI, WebSocket, WebSocketDisconnect
active_connections = []


app = FastAPI()

@app.get('/')
def home():
    return {"message":"hello world"}

@app.websocket("/ws")
async def socket_home(websocket: WebSocket):
    print("WebSocket connection sucessfull")
    await websocket.accept()
    active_connections.append(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            print(f"data recieved {data}")
    
            #sending data to all connected clients
            # print()
            # print()
            # print()
            # print(active_connections)
            # print()
            # print()
            # print()
            for client in active_connections:
                if client != websocket:
                    client.send_text(" this message is send by another connected user ")
    except WebSocketDisconnect:
        active_connections.remove(websocket)
        print(" one client has been disconnected ")