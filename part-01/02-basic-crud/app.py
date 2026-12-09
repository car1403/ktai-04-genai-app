from fastapi import FastAPI
from fastapi import HTTPException
from pydantic import BaseModel

app = FastAPI(title="내가 만드는 상담 API")


@app.get("/health")
def health():
    return {"status": "ok"}




class ItemInput(BaseModel):
    name: str


item = None


@app.post("/item", status_code=201)
def create_item(data: ItemInput):
    global item
    item = {"name": data.name}
    return item


@app.get("/item")
def read_item():
    if item is None:
        raise HTTPException(status_code=404, detail="자료가 없습니다.")
    return item


@app.put("/item")
def update_item(data: ItemInput):
    global item
    if item is None:
        raise HTTPException(status_code=404, detail="자료가 없습니다.")
    item = {"name": data.name}
    return item


@app.delete("/item")
def delete_item():
    global item
    if item is None:
        raise HTTPException(status_code=404, detail="자료가 없습니다.")
    item = None
    return {"deleted": True}
