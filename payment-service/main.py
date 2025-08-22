from fastapi import FastAPI

app = FastAPI()

@app.get("/payments")
def read_payments():
    return [{"id": 201, "amount": 999.99, "status": "paid"}]