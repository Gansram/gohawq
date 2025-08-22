from fastapi import FastAPI

app = FastAPI()

@app.get("/users")
def read_users():
    return [{"id": 1, "name": "Alice"}, {"id": 2, "name": "Bob"}]