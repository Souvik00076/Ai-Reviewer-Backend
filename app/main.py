from fastapi import FastAPI

from app.controllers.item_controller import router as item_router
from app.controllers.webhook_controller import router as webhook_router

app = FastAPI(title="AI Reviewer API")

app.include_router(item_router)
app.include_router(webhook_router)


@app.get("/health")
def health():
    return {"status": "ok"}
