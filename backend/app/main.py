from itertools import count

from fastapi import FastAPI, HTTPException, status

from app.schemas import MonitorCreate, MonitorUpdate, MonitorPatch

# Initialize the FastAPI application and configure API metadata.
app = FastAPI(
    title="OpsWatch",
    description="Infrastructure Monitoring & Incident Management",
    version="0.1.0"
)

# Store monitors in memory using their IDs as dictionary keys.
monitors: dict[int, dict] = {}

# Generate unique sequential monitor IDs within this process.
monitor_id_counter = count(start=1)

# Check whether the API is running and responding to requests.
@app.get("/health")
def health_check():
    return {"status": "ok"}

# Create a new monitor and store it in memory.
@app.post("/monitors", status_code=status.HTTP_201_CREATED)
def create_monitor(monitor: MonitorCreate):
    monitor_id = next(monitor_id_counter)

    new_monitor = {
        "id": monitor_id,
        **monitor.model_dump()
    }

    monitors[monitor_id] = new_monitor

    return new_monitor

# Retrieve all monitors currently stored in memory.
@app.get("/monitors")
def get_monitors():
    return list(monitors.values())

# Retrieve a specific monitor by its ID.
@app.get("/monitors/{monitor_id}")
def get_monitor(monitor_id: int):
    monitor = monitors.get(monitor_id)

    if monitor is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Monitor not found"
        )

    return monitor


# Replace an existing monitor while preserving its original ID.
@app.put("/monitors/{monitor_id}")
def update_monitor(monitor_id: int, monitor: MonitorUpdate):
    if monitor_id not in monitors:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Monitor not found"
        )

    updated_monitor = {
        "id": monitor_id,
        **monitor.model_dump()
    }

    monitors[monitor_id] = updated_monitor

    return updated_monitor

# Update only the provided fields of an existing monitor.
@app.patch("/monitors/{monitor_id}")
def patch_monitor(monitor_id: int, monitor: MonitorPatch):
    existing_monitor = monitors.get(monitor_id)

    if existing_monitor is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Monitor not found"
        )

    update_data = monitor.model_dump(exclude_unset=True)

    if None in update_data.values():
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Monitor fields cannot be null"
        )

    existing_monitor.update(update_data)

    return existing_monitor


# Delete an existing monitor by its ID.
@app.delete("/monitors/{monitor_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_monitor(monitor_id: int):
    if monitor_id not in monitors:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Monitor not found"
        )

    del monitors[monitor_id]