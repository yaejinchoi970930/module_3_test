from pydantic import BaseModel, Field, field_validator
from datetime import datetime
from typing import Optional, List
from models import ActionEnum, ProtocolEnum, SeverityEnum


class FirewallLogBase(BaseModel):
    source_ip: str = Field(..., min_length=7, max_length=15)
    destination_ip: str = Field(..., min_length=7, max_length=15)
    source_port: int = Field(..., ge=0, le=65535)
    destination_port: int = Field(..., ge=0, le=65535)
    protocol: ProtocolEnum
    action: ActionEnum
    packet_size: int = Field(..., gt=0)
    interface: str
    rule_id: Optional[str] = None
    severity: SeverityEnum
    is_processed: bool = False
    notes: Optional[str] = None

    @field_validator('source_ip', 'destination_ip')
    @classmethod
    def validate_ip(cls, v):
        parts = v.split('.')
        if len(parts) != 4:
            raise ValueError('Invalid IP address format')
        for part in parts:
            if not part.isdigit() or not 0 <= int(part) <= 255:
                raise ValueError('Invalid IP address format')
        return v


class FirewallLogCreate(FirewallLogBase):
    pass


class FirewallLogUpdate(BaseModel):
    source_ip: Optional[str] = None
    destination_ip: Optional[str] = None
    source_port: Optional[int] = Field(None, ge=0, le=65535)
    destination_port: Optional[int] = Field(None, ge=0, le=65535)
    protocol: Optional[ProtocolEnum] = None
    action: Optional[ActionEnum] = None
    packet_size: Optional[int] = Field(None, gt=0)
    interface: Optional[str] = None
    rule_id: Optional[str] = None
    severity: Optional[SeverityEnum] = None
    is_processed: Optional[bool] = None
    notes: Optional[str] = None


class FirewallLog(FirewallLogBase):
    id: int
    timestamp: datetime

    class Config:
        from_attributes = True


class FirewallLogList(BaseModel):
    total: int
    logs: List[FirewallLog]
    skip: int
    limit: int
