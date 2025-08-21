from datetime import date
from typing import Optional

from pydantic import BaseModel, Field


class WorkerBase(BaseModel):
    name: str = Field(..., max_length=255)
    cc: int = Field(..., ge=1, le=999999999999999, description="Worker ID number, up to 15 digits")
    address: str = Field(..., max_length=255)
    phone: str = Field(..., max_length=255)

    eps_name: str = Field(..., max_length=255)
    eps_affiliation_date: Optional[date] = None
    eps_end_date: Optional[date] = None

    pension_name: str = Field(..., max_length=255)

    ccf_name: str = Field(default="COMFENALCO", max_length=255)
    ccf_affiliation_date: Optional[date] = None
    ccf_end_date: Optional[date] = None

    arl_name: str = Field(default="POSITIVA", max_length=255)
    arl_affiliation_date: Optional[date] = None
    arl_end_date: Optional[date] = None

    class Config:
        from_attributes = True

class WorkerCreate(WorkerBase):
    """Modelo para crear trabajadores (sin ID)."""
    pass


class WorkerResponse(WorkerBase):
    """Modelo para devolver trabajadores (incluye ID)."""
    id: int

    class Config:
        from_attributes = True
