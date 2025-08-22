from fastapi import FastAPI

app = FastAPI()

@app.get("/orders")
def read_orders():
    return [{"id": 101, "product_id": 1, "quantity": 2}]