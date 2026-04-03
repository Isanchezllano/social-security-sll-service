from datetime import date
from typing import Optional

from pydantic import BaseModel, Field


class WorkerBase(BaseModel):
    name: str = Field(..., max_length=255, description="Worker's full name, including lastname. Maximum length: 255 characters")
    cc: int = Field(..., ge=1, le=999999999999999, description="Worker's identification number (CC). Maximum length: 15 digits")
    address: str = Field(..., max_length=255, description="Worker's residential address. Maximum length: 255 characters")
    phone: str = Field(..., max_length=255, description="Worker's phone number. Maximum length: 255 characters")

    eps_name: str = Field(..., max_length=255, description="Worker's EPS name. Maximum length: 255 characters")
    eps_affiliation_date: Optional[date] = Field(None, description="Date when worker was affiliated to EPS (format: YYYY-MM-DD)")
    eps_end_date: Optional[date] = Field(None, description="Date when worker ended EPS affiliation (format: YYYY-MM-DD)")

    pension_name: str = Field(..., max_length=255, description="Worker's pension name. Maximum length: 255 characters")

    ccf_name: str = Field(default="COMFENALCO", max_length=255, description="Worker's CCF name. Default: 'COMFENALCO'")
    ccf_affiliation_date: Optional[date] = Field(None, description="Date when worker was affiliated to CCF (format: YYYY-MM-DD)")
    ccf_end_date: Optional[date] = Field(None, description="Date when worker ended CCF affiliation (format: YYYY-MM-DD)")

    arl_name: str = Field(default="POSITIVA", max_length=255, description="Worker's ARL name. Default: 'POSITIVA'")
    arl_affiliation_date: Optional[date] = Field(None, description="Date when worker was affiliated to ARL (format: YYYY-MM-DD)")
    arl_end_date: Optional[date] = Field(None, description="Date when worker ended ARL affiliation (format: YYYY-MM-DD)")


class WorkerCreate(WorkerBase):
    """Modelo para crear trabajadores (sin ID)."""
    pass


class WorkerResponse(WorkerBase):
    """Modelo para devolver trabajadores (incluye ID)."""
    id: int

    class Config:
        from_attributes = True

class WorkerUpdate(BaseModel):
    name: Optional[str] = None
    cc: Optional[int] = None
    address: Optional[str] = None
    phone: Optional[str] = None

    eps_name: Optional[str] = None
    eps_affiliation_date: Optional[date] = None
    eps_end_date: Optional[date] = None

    pension_name: Optional[str] = None

    ccf_name: Optional[str] = None
    ccf_affiliation_date: Optional[date] = None
    ccf_end_date: Optional[date] = None

    arl_name: Optional[str] = None
    arl_affiliation_date: Optional[date] = None
    arl_end_date: Optional[date] = None

    class Config:
        from_attributes = True
