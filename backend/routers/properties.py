from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from database import SessionLocal
import models

router = APIRouter(prefix="/properties", tags=["Properties"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/")
def get_properties(
    state: str = Query("", alias="state"),
    authority: str = Query("", alias="authority"),
    db: Session = Depends(get_db)
):
    query = db.query(models.Property)

    if state:
        query = query.filter(models.Property.state == state)

    if authority:
        query = query.filter(models.Property.authority == authority)

    return query.all()
