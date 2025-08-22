from fastapi import FastAPI

app = FastAPI()

@app.get("/thirdparty")
def get_third_party_data():
    return [{"id": 501, "service": "Logistics"}]