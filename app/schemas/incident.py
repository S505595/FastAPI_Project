
from pydantic import BaseModel, Field, field_validator
from typing import Optional, Literal


class IncidentCreate(BaseModel):

    title: str = Field(
        min_length=5,
        max_length=150
    )

    description: str = Field(
        min_length=10,
        max_length=500
    )

    service_name: str

    severity: Literal[
        "low", "medium", "high", "critical"
    ]

    assigned_to: Optional[str] = None


    @field_validator("service_name")
    @classmethod
    def validate_service_name(cls, value):

        value = value.strip().lower()

        if not value:
            raise ValueError("Service name cannot be empty")

        return value


    @field_validator("title")
    @classmethod
    def validate_title(cls, value):

        return value.strip()


class IncidentUpdate(BaseModel):

    title: Optional[str] = Field(
        default=None,
        min_length=5,
        max_length=150
    )

    description: Optional[str] = None

    severity: Optional[
        Literal["low", "medium", "high", "critical"]
    ] = None

    status: Optional[
        Literal["open", "investigating", "resolved"]
    ] = None

    assigned_to: Optional[str] = None


class IncidentResponse(BaseModel):

    id: int
    title: str
    description: str
    service_name: str
    severity: str
    status: str
    assigned_to: Optional[str]

    model_config = {
        "from_attributes": True
    }
