from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(
    title="KiCad AI Design Assistant",
    version="1.0.0",
    description="",
    docs_url="/docs",
    redoc_url=None
)

app.include_router(router)

@app.get("/")
def home():
    return {
        "message": "KiCad AI Design Assistant",
        "version": "1.0.0",
        "docs": "/docs"
    }