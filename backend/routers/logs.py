from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional
import crud
import schemas
import models
from database import get_db

router = APIRouter(prefix="/logs", tags=["logs"])


@router.get("/", response_model=schemas.FirewallLogList)
def list_logs(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    source_ip: Optional[str] = None,
    action: Optional[models.ActionEnum] = None,
    severity: Optional[models.SeverityEnum] = None,
    is_processed: Optional[bool] = None,
    db: Session = Depends(get_db),
):
    """
    Get a list of firewall logs with pagination and optional filtering.
    """
    logs, total = crud.get_logs(
        db=db,
        skip=skip,
        limit=limit,
        source_ip=source_ip,
        action=action,
        severity=severity,
        is_processed=is_processed,
    )
    return schemas.FirewallLogList(total=total, logs=logs, skip=skip, limit=limit)


@router.get("/{log_id}", response_model=schemas.FirewallLog)
def get_log(log_id: int, db: Session = Depends(get_db)):
    """
    Get a single firewall log by ID.
    """
    db_log = crud.get_log(db, log_id=log_id)
    if db_log is None:
        raise HTTPException(status_code=404, detail="Log not found")
    return db_log


@router.post("/", response_model=schemas.FirewallLog, status_code=201)
def create_log(log: schemas.FirewallLogCreate, db: Session = Depends(get_db)):
    """
    Create a new firewall log.
    """
    return crud.create_log(db=db, log=log)


@router.patch("/{log_id}", response_model=schemas.FirewallLog)
def update_log(log_id: int, log: schemas.FirewallLogUpdate, db: Session = Depends(get_db)):
    """
    Update an existing firewall log.
    """
    db_log = crud.update_log(db, log_id=log_id, log=log)
    if db_log is None:
        raise HTTPException(status_code=404, detail="Log not found")
    return db_log


@router.delete("/{log_id}", status_code=204)
def delete_log(log_id: int, db: Session = Depends(get_db)):
    """
    Delete a firewall log.
    """
    success = crud.delete_log(db, log_id=log_id)
    if not success:
        raise HTTPException(status_code=404, detail="Log not found")
    return None
