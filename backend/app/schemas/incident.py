from typing import Literal

from pydantic import BaseModel, Field


class IncidentCreate(BaseModel):
    title: str = Field(min_length=5, max_length=100)
    description: str = Field(min_length=10)
    severity: Literal["low", "medium", "high", "critical"]
    service: str
    source: str
    assigned_agent: str | None = None


class IncidentUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=5, max_length=100)
    description: str | None = Field(default=None, min_length=10)
    severity: Literal["low", "medium", "high", "critical"] | None = None
    service: str | None = None
    source: str | None = None
    assigned_agent: str | None = None
