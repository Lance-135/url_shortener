from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.middlewares import get_middlewares
from app.api.url_shortner import url_module


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print("before startup")
    yield
    print("shutting down server")
    # Shutdown


def create_app() -> FastAPI:
    app_ = FastAPI(
        title="FastAPI starter kit",
        description="FastAPI starter kit that is needed for every fastapi project.",
        version="1.0.0",
        docs_url="/docs",
        lifespan=lifespan,
        middleware=get_middlewares(),
        debug=True,
    )

    @app_.get("/api/health")
    def health():
        return {"status": "ok"}

    # binding rounters here
    app_.include_router(url_module)
    return app_


app = create_app()
