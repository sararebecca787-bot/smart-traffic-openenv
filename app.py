from fastapi import FastAPI
app = FastAPI()

@app.get("/reset")
def reset():
    return {"status": "reset ok"}

@app.get("/state")
def state():
    return {"status": "state ok"}
