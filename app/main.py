# app/main.py
from fastapi import FastAPI
from app.db.database import engine, Base
from app.api.endpoints import desserts

# Initialize the database and create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Dessert API",
    description="API for managing dessert posts and recipes.",
    version="1.0.0",
)

# Include the routers
app.include_router(
    desserts.router,
    prefix="/api/desserts",
    tags=["desserts"],
)

@app.get("/", tags=["Root"])
def read_root():
    return {"message": "Welcome to the Dessert API!"}