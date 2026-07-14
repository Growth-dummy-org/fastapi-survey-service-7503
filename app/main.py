from fastapi import FastAPI

from . import store
from .models import Survey

# build variant 1
app = FastAPI(title="Survey service", version="0.1.1")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/surveys")
def search(name: str = ""):
    return store.find_by_name(name)


@app.post("/surveys")
def create(item: Survey):
    store.add(item.name)
    return item
