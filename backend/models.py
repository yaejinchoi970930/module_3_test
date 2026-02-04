from sqlalchemy import Column, Integer, String, DateTime, Boolean, Enum
from sqlalchemy.sql import func
from database import Base
import enum


class ActionEnum(str, enum.Enum):
    ALLOW = "ALLOW"
    DENY = "DENY"
    DROP = "DROP"


class ProtocolEnum(str, enum.Enum):
    TCP = "TCP"
    UDP = "UDP"
    ICMP = "ICMP"


class SeverityEnum(str, enum.Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"


class FirewallLog(Base):
    __tablename__ = "firewall_logs"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime(timezone=True), server_default=func.now(), index=True)
    source_ip = Column(String, nullable=False, index=True)
    destination_ip = Column(String, nullable=False)
    source_port = Column(Integer, nullable=False)
    destination_port = Column(Integer, nullable=False)
    protocol = Column(Enum(ProtocolEnum), nullable=False)
    action = Column(Enum(ActionEnum), nullable=False, index=True)
    packet_size = Column(Integer, nullable=False)
    interface = Column(String, nullable=False)
    rule_id = Column(String, nullable=True)
    severity = Column(Enum(SeverityEnum), nullable=False, index=True)
    is_processed = Column(Boolean, default=False, index=True)
    notes = Column(String, nullable=True)
