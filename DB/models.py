from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class User(Base):
    __tablename__ = "users"
    user_id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    age = Column(Integer, nullable=False)

    books = relationship("Book", back_populates="owner", cascade="all, delete")  # ลบ user → ลบ book ด้วย

class Book(Base):
    __tablename__ = "books"
    book_id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    price = Column(Integer)
    owner_id = Column(Integer, ForeignKey("users.user_id"))

    owner = relationship("User", back_populates="books")

    # CREATE TABLE books (
    # book_id INTEGER PRIMARY KEY AUTOINCREMENT,
    # title TEXT NOT NULL,
    # description TEXT,
    # owner_id INTEGER NOT NULL,
    # FOREIGN KEY (owner_id) REFERENCES users(id) ON DELETE CASCADE
    # );