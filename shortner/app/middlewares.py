from typing import List
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware import Middleware


def get_middlewares() -> List[Middleware]:
    middlewares = [
        Middleware(
            CORSMiddleware,
            allow_origins=["*"],
            allow_credentials=True,
            allow_methods=["*"],
            allow_headers=["*"],
        ),
    ]
    return middlewares
