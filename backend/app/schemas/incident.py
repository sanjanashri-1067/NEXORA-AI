from typing import Literal

from pydantic import BaseModel, Field


class IncidentCreate(BaseModel):
    title: str = Field(min_length=5, max_length=100)
    description: str = Field(min_length=10)
    severity: Literal["low", "medium", "high", "critical"]
    service: str
    source: str


class IncidentUpdate(BaseModel):
    title: str = Field(min_length=5, max_length=100)
    description: str = Field(min_length=10)
    severity: Literal["low", "medium", "high", "critical"]
    service: str
    source: str
