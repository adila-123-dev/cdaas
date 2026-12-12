from fastapi import FastAPI
from controller.app.api.nodes import router as nodes_router

app = FastAPI(title="CDaaS Controller")


@app.get("/health")
def health_check():
    return {"status": "ok"}


app.include_router(nodes_router)