from fastapi import FastAPI
from simulacao import step
from fastapi.responses import FileResponse

app = FastAPI()
@app.get("/status")
def status():
    return step()

@app.get("/")
def home():
    return FileResponse("index.html")