from fastapi import FastAPI

app = FastAPI()

@app.get("/products")
def read_products():
    return [{"id": 1, "name": "Laptop"}, {"id": 2, "name": "Phone"}]