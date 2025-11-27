from fastapi import FastAPI
from app.core import config
from app.core.database import engine, Base
from app.routes import ingest, health

app = FastAPI(title="Visitor AI Backend")

# include routers
app.include_router(health.router)
app.include_router(ingest.router, prefix="/api")


@app.on_event("startup")
async def on_startup():
    # create DB tables
    Base.metadata.create_all(bind=engine)


@app.get("/", tags=["root"])
async def root():
    return {"message": "Visitor AI Backend is running"}
