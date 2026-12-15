from itertools import count

from fastapi import APIRouter, HTTPException, status

from app.schemas import (
    MonitorCreate,
    MonitorUpdate,
    MonitorPatch,
    MonitorResponse
)


# Group all monitor-related endpoints under a common URL prefix.
router = APIRouter(
    prefix="/monitors",
    tags=["Monitors"]
)


# Store monitors in memory using their IDs as dictionary keys.
monitors: dict[int, dict] = {}

# Generate unique sequential monitor IDs within this process.
monitor_id_counter = count(start=1)


# Create a new monitor and store it in memory.
@router.post(
    "",
    status_code=status.HTTP_201_CREATED,
    response_model=MonitorResponse
)
def create_monitor(monitor: MonitorCreate):
    monitor_id = next(monitor_id_counter)

    new_monitor = {
        "id": monitor_id,
        **monitor.model_dump()
    }

    monitors[monitor_id] = new_monitor

    return new_monitor


# Retrieve all monitors currently stored in memory.
@router.get("", response_model=list[MonitorResponse])
def get_monitors():
    return list(monitors.values())


# Retrieve a specific monitor by its ID.
@router.get("/{monitor_id}", response_model=MonitorResponse)
def get_monitor(monitor_id: int):
    monitor = monitors.get(monitor_id)

    if monitor is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Monitor not found"
        )

    return monitor


# Replace an existing monitor while preserving its original ID.
@router.put("/{monitor_id}", response_model=MonitorResponse)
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
@router.patch("/{monitor_id}", response_model=MonitorResponse)
def patch_monitor(monitor_id: int, monitor: MonitorPatch):
    existing_monitor = monitors.get(monitor_id)

    if existing_monitor is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Monitor not found"
        )

    # Extract only the fields explicitly provided by the client.
    update_data = monitor.model_dump(exclude_unset=True)

    # Prevent explicit null values from overwriting existing data.
    if None in update_data.values():
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Monitor fields cannot be null"
        )

    existing_monitor.update(update_data)

    return existing_monitor


# Delete an existing monitor by its ID.
@router.delete("/{monitor_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_monitor(monitor_id: int):
    if monitor_id not in monitors:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Monitor not found"
        )

    del monitors[monitor_id]