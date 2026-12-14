from fastapi import FastAPI
from simulacao import step
from simulacao import state
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI()

app.mount("/models", StaticFiles(directory="models"), name="models")

@app.get("/status")
def status():
    return step()

@app.get("/")
def home():
    return FileResponse("index.html")

@app.get("/defeito")
def defeito():
    state["fault"] = True
    return state

@app.get("/reparo")
def reparo():
    state["fault"] = False
    return state