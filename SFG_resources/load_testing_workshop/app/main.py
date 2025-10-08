# app/main.py
from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI()

@app.get("/")
def home():
    return JSONResponse(content={"message": "Hello, from SFG Workshop!"})

@app.get("/items/{item_id}")
def get_item(item_id: int):
    return {"item_id": item_id, "status": "ok"}
