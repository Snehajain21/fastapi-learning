from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello World"}

@app.get("/items/{item_id}")
def read_item(item_id: int):
    return {"item_id": item_id}

from enum import Enum

class ModelName(str, Enum):
    bmw = "bmw"
    audi = "audi"
    tesla = "tesla"

@app.get("/models/{model_name}")
def get_model(model_name: ModelName):
    return {"model_name": model_name}