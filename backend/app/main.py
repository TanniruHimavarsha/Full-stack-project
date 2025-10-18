import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .config import load_settings
from .routers import auth as auth_router
from .routers import files as files_router
from .routers import processing as processing_router
from .routers import export as export_router
from .routers import queries as queries_router


settings = load_settings()

app = FastAPI(title="Multimodal Data Processing System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health():
    return {"status": "ok"}

app.include_router(auth_router.router)
app.include_router(files_router.router)
app.include_router(processing_router.router)
app.include_router(export_router.router)
app.include_router(queries_router.router)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug,
    )


