# app/models/dessert.py
from sqlalchemy import Column, Integer, String, Float, Boolean
from app.db.database import Base

class Dessert(Base):
    __tablename__ = "desserts"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), index=True, nullable=False)
    description = Column(String(500), nullable=True)
    price = Column(Float, nullable=False)
    is_vegan = Column(Boolean, default=False)
    image_url = Column(String(255), nullable=True)