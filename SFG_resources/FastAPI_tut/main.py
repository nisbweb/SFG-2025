from fastapi import FastAPI, HTTPException

app = FastAPI()
items = []

@app.get("/")
def root():
    return {"message": "Hello World"}

# POST using query parameter: /items?item=apple
@app.post("/items")
def create_items(item: str):
    items.append(item)
    return {"items": items}

@app.get("/items/{item_id}")
def get_item(item_id: int):
    if 0 <= item_id < len(items):
        return {"item_id": item_id, "name": items[item_id]}
    else:
        raise HTTPException(status_code=404, detail="Item not found")

@app.get("/items_get/")
def list_items(limit: int = 10):
    return {"items": items[:limit]}
