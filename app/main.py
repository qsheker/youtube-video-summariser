from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(title="YouTube Video Summariser")
app.include_router(router)