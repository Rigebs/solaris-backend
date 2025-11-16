# app/api/v1/endpoints/desserts.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.schemas import dessert as schemas
from app.crud import dessert as crud
from app.db.database import get_db

router = APIRouter()

# 1. CREATE Dessert
@router.post("/", response_model=schemas.Dessert, status_code=201)
def create_new_dessert(dessert: schemas.DessertCreate, db: Session = Depends(get_db)):
    # You could add logic here to check for duplicate names if necessary
    return crud.create_dessert(db=db, dessert=dessert)

# 2. READ all Desserts
@router.get("/", response_model=List[schemas.Dessert])
def read_all_desserts(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    desserts = crud.get_desserts(db, skip=skip, limit=limit)
    return desserts

# 3. READ single Dessert
@router.get("/{dessert_id}", response_model=schemas.Dessert)
def read_dessert(dessert_id: int, db: Session = Depends(get_db)):
    db_dessert = crud.get_dessert(db, dessert_id=dessert_id)
    if db_dessert is None:
        raise HTTPException(status_code=404, detail="Dessert not found")
    return db_dessert

# 4. UPDATE Dessert
@router.put("/{dessert_id}", response_model=schemas.Dessert)
def update_existing_dessert(dessert_id: int, dessert: schemas.DessertUpdate, db: Session = Depends(get_db)):
    updated_dessert = crud.update_dessert(db, dessert_id=dessert_id, dessert_update=dessert)
    if updated_dessert is None:
        raise HTTPException(status_code=404, detail="Dessert not found")
    return updated_dessert

# 5. DELETE Dessert
@router.delete("/{dessert_id}", status_code=204)
def delete_existing_dessert(dessert_id: int, db: Session = Depends(get_db)):
    success = crud.delete_dessert(db, dessert_id=dessert_id)
    if not success:
        raise HTTPException(status_code=404, detail="Dessert not found")
    # Return status 204 (No Content) for successful deletion
    return {"ok": True}