from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .api import health

app = FastAPI(title="Task Hub API")

# CORS – frontend runs on Vite (5173)
origins = [
    "http://localhost:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router)
