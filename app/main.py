
from fastapi import FastAPI, Request
from time import perf_counter

from app.database import Base, engine
from app.models.incident import Incident
from app.routers import incidents


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="SRE Incident Management Platform",
    description="Production-style incident management API",
    version="1.0.0"
)


@app.middleware("http")
async def request_timing_middleware(request: Request, call_next):

    start_time = perf_counter()

    response = await call_next(request)

    duration = perf_counter() - start_time

    response.headers["X-Process-Time"] = str(duration)

    return response


app.include_router(incidents.router)


@app.get("/")
def home():

    return {
        "message": "Welcome to SRE Incident Management Platform",
        "status": "running"
    }


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }
