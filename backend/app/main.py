from fastapi import FastAPI

from app.routers import monitors


# Initialize the FastAPI application and configure API metadata.
app = FastAPI(
    title="OpsWatch",
    description="Infrastructure Monitoring & Incident Management",
    version="0.1.0"
)


# Register all monitor endpoints with the FastAPI application.
app.include_router(monitors.router)


# Check whether the API is running and responding to requests.
@app.get("/health")
def health_check():
    return {"status": "ok"}