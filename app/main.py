from fastapi import FastAPI

from app.controllers.item_controller import router as item_router

app = FastAPI(title="AI Reviewer API")

app.include_router(item_router)


@app.get("/health")
def health():
    return {"status": "ok"}
