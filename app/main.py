from fastapi import FastAPI

from .config import settings
from .database import engine, Base, SessionLocal
from . import crud, models
from .routers import auth_router, books_router

# Create tables on startup
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.api.title,
    description=settings.api.description,
    version=settings.api.version,
    docs_url=settings.api.docs_url,
    redoc_url=settings.api.redoc_url,
)

# Seed mock data
@app.on_event("startup")
def startup_db_seed():
    db = SessionLocal()
    try:
        crud.seed_data(db)
    finally:
        db.close()

# Include Routers
app.include_router(auth_router.router)
app.include_router(books_router.router)

@app.get("/")
async def root():
    return {"message": settings.api.root_message}
