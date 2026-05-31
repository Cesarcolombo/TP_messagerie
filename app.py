@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            # Wait for a message from ANY client
            data = await websocket.receive_text()
            # Send that message out to EVERYONE
            await manager.broadcast(data)
    except WebSocketDisconnect:
        manager.disconnect(websocket)