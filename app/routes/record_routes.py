from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.database import get_db
from app.models.record import Record
from app.schemas.record import RecordCreate
from app.services.auth import require_role
from typing import Optional, List

router = APIRouter()

# ➕ CREATE RECORD (Admin only)
@router.post("/records")
def create_record(
    record: RecordCreate,
    db: Session = Depends(get_db),
    role: str = Depends(require_role(["admin"]))
):
    new_record = Record(**record.dict())
    db.add(new_record)
    db.commit()
    db.refresh(new_record)

    return {"message": "Record created", "data": new_record}


# 📄 GET RECORDS (All roles) with Pagination + Search
@router.get("/records")
def get_records(
    db: Session = Depends(get_db),
    role: str = Depends(require_role(["admin", "analyst", "viewer"])),
    skip: int = 0,                     # Pagination: number of records to skip
    limit: int = 10,                   # Pagination: maximum number of records
    type: Optional[str] = Query(None), # Filter by type
    category: Optional[str] = Query(None), # Filter by category
    search: Optional[str] = Query(None)    # Search in notes
):
    query = query = db.query(Record).filter(Record.is_active == True)

    # Apply type/category filters
    if type:
        query = query.filter(Record.type == type)
    if category:
        query = query.filter(Record.category == category)

    # Apply search filter (case-insensitive)
    if search:
        query = query.filter(Record.notes.ilike(f"%{search}%"))

    # Apply pagination
    query = query.offset(skip).limit(limit)

    return query.all()


# ✏️ UPDATE RECORD (Admin only)
@router.put("/records/{record_id}")
def update_record(
    record_id: int,
    record: RecordCreate,
    db: Session = Depends(get_db),
    role: str = Depends(require_role(["admin"]))
):
    existing = db.query(Record).filter(Record.id == record_id).first()

    if not existing or not existing.is_active:
        raise HTTPException(status_code=404, detail="Record not found or inactive")

    for key, value in record.dict().items():
        setattr(existing, key, value)

    db.commit()
    db.refresh(existing)

    return {"message": "Record updated", "data": existing}


# ❌ DELETE RECORD (Admin only)
@router.delete("/records/{record_id}")
def delete_record(
    record_id: int,
    db: Session = Depends(get_db),
    role: str = Depends(require_role(["admin"]))
):
    record = db.query(Record).filter(Record.id == record_id).first()

    if not record:
        raise HTTPException(status_code=404, detail="Record not found")

    # 🔥 SOFT DELETE
    record.is_active = False
    db.commit()

    return {"message": "Record soft deleted"}