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