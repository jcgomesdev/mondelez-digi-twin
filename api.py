from fastapi import FastAPI

app = FastAPI()
@app.get("/status")

def status():
    return {"temp": 180, "flour": 100}