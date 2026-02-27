from typing import List
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware import Middleware
from app.settings import settings


def get_middlewares() -> List[Middleware]:
    middlewares = [
        Middleware(
            CORSMiddleware,
            allow_origins=[settings.CORS_ORIGIN],
            allow_credentials=True,
            allow_methods=["*"],
            allow_headers=["*"],
        ),
    ]
    return middlewares
