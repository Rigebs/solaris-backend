# app/schemas/dessert.py
from pydantic import BaseModel
from typing import Optional

# Base Schema (Common fields for input/output)
class DessertBase(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    is_vegan: Optional[bool] = False
    image_url: Optional[str] = None

# Schema for creating a new dessert (Input)
class DessertCreate(DessertBase):
    # No extra fields needed, inherits all from Base
    pass

# Schema for updating an existing dessert (Input)
class DessertUpdate(DessertBase):
    # All fields should be optional when updating
    name: Optional[str] = None
    price: Optional[float] = None

# Schema for returning a dessert (Output)
class Dessert(DessertBase):
    id: int

    class Config:
        # Pydantic will use the field names as they are
        # (e.g., id instead of _sa_instance_state)
        from_attributes = True