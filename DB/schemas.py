from pydantic import BaseModel

# User Schemas
class UserCreate(BaseModel):
    name: str
    age: int

class UserResponse(BaseModel):
    user_id: int
    name: str
    age: int

    class Config:
        orm_mode = True

# Book Schemas
class BookCreate(BaseModel):
    title: str
    price: int
    
class BookResponse(BaseModel):
    book_id: int
    title: str
    price: int 
    owner_id: int

    class Config:
        orm_mode = True
