from fastapi import FastAPI

app = FastAPI()

@app.get("/notifications")
def read_notifications():
    return [{"id": 301, "message": "Order shipped!"}]