# app/crud/dessert.py
from sqlalchemy.orm import Session
from app.models import dessert as models
from app.schemas import dessert as schemas

# READ operations
def get_dessert(db: Session, dessert_id: int):
    return db.query(models.Dessert).filter(models.Dessert.id == dessert_id).first()

def get_desserts(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Dessert).offset(skip).limit(limit).all()

# CREATE operation
def create_dessert(db: Session, dessert: schemas.DessertCreate):
    db_dessert = models.Dessert(**dessert.model_dump())
    db.add(db_dessert)
    db.commit()
    db.refresh(db_dessert)
    return db_dessert

# UPDATE operation
def update_dessert(db: Session, dessert_id: int, dessert_update: schemas.DessertUpdate):
    db_dessert = get_dessert(db, dessert_id)
    if db_dessert:
        update_data = dessert_update.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_dessert, key, value)
        
        db.add(db_dessert)
        db.commit()
        db.refresh(db_dessert)
    return db_dessert

# DELETE operation
def delete_dessert(db: Session, dessert_id: int):
    db_dessert = get_dessert(db, dessert_id)
    if db_dessert:
        db.delete(db_dessert)
        db.commit()
        return True
    return False