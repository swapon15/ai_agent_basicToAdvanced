from fastapi import FastAPI
from .routes import router

app = FastAPI(title="Mock CI API")

app.include_router(router)