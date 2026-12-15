from pydantic import BaseModel, Field, HttpUrl


# Defines and validates the data required to create a new monitor.
class MonitorCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    url: HttpUrl
    interval: int = Field(default=60, gt=0)
    enabled: bool = True


# Validate all fields required to replace an existing monitor.
class MonitorUpdate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    url: HttpUrl
    interval: int = Field(gt=0)
    enabled: bool


# Validate fields provided for a partial monitor update.
class MonitorPatch(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    url: HttpUrl | None = None
    interval: int | None = Field(default=None, gt=0)
    enabled: bool | None = None


# Define the monitor fields returned to API clients.
class MonitorResponse(BaseModel):
    id: int
    name: str
    url: HttpUrl
    interval: int
    enabled: bool