from fastapi import FastAPI


# Initialize the FastAPI application and configure API metadata.
app = FastAPI(
    title="OpsWatch",
    description="Infrastructure Monitoring & Incident Management",
    version="0.1.0"
)


# Check whether the API is running and responding to requests.
@app.get("/health")
def health_check():
    return {"status": "ok"}