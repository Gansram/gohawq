from fastapi import FastAPI

app = FastAPI()

@app.get("/live")
def get_live_streams():
    return [{"id": 401, "title": "Fashion Show"}]