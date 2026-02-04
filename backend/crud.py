from sqlalchemy.orm import Session
from sqlalchemy import and_
from typing import Optional, List
import models
import schemas


def get_log(db: Session, log_id: int) -> Optional[models.FirewallLog]:
    """Get a single firewall log by ID"""
    return db.query(models.FirewallLog).filter(models.FirewallLog.id == log_id).first()


def get_logs(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    source_ip: Optional[str] = None,
    action: Optional[models.ActionEnum] = None,
    severity: Optional[models.SeverityEnum] = None,
    is_processed: Optional[bool] = None,
) -> tuple[List[models.FirewallLog], int]:
    """Get paginated firewall logs with optional filtering"""
    query = db.query(models.FirewallLog)

    # Apply filters
    filters = []
    if source_ip:
        filters.append(models.FirewallLog.source_ip == source_ip)
    if action:
        filters.append(models.FirewallLog.action == action)
    if severity:
        filters.append(models.FirewallLog.severity == severity)
    if is_processed is not None:
        filters.append(models.FirewallLog.is_processed == is_processed)

    if filters:
        query = query.filter(and_(*filters))

    # Get total count before pagination
    total = query.count()

    # Apply pagination and ordering
    logs = query.order_by(models.FirewallLog.timestamp.desc()).offset(skip).limit(limit).all()

    return logs, total


def create_log(db: Session, log: schemas.FirewallLogCreate) -> models.FirewallLog:
    """Create a new firewall log"""
    db_log = models.FirewallLog(**log.model_dump())
    db.add(db_log)
    db.commit()
    db.refresh(db_log)
    return db_log


def update_log(
    db: Session, log_id: int, log: schemas.FirewallLogUpdate
) -> Optional[models.FirewallLog]:
    """Update an existing firewall log"""
    db_log = get_log(db, log_id)
    if not db_log:
        return None

    update_data = log.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_log, field, value)

    db.commit()
    db.refresh(db_log)
    return db_log


def delete_log(db: Session, log_id: int) -> bool:
    """Delete a firewall log"""
    db_log = get_log(db, log_id)
    if not db_log:
        return False

    db.delete(db_log)
    db.commit()
    return True
