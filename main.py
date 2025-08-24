# pip install fastapi uvicorn[standard] sqlalchemy

from fastapi import FastAPI
from database import Base, engine
from Routers import users, books

# สร้าง tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

# Include routers
app.include_router(users.router)
app.include_router(books.router)
