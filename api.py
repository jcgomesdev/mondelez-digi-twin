from fastapi import FastAPI
from simulacao import step

app = FastAPI()
@app.get("/status")

def status():
    return step()