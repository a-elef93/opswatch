from fastapi import FastAPI

app = FastAPI(
    title="OpsWatch",
    description="Infrastructure Monitoring & Incident Management",
    version="0.1.0"
)


@app.get("/health")
def health_check():
    return {"status": "ok"}