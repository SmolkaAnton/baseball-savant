from fastapi import FastAPI
from .routes import player_routes

app = FastAPI(title="Mini Baseball Savant")

app.include_router(player_routes.router)
