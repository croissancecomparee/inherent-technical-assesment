from sqlmodel import SQLModel

class UserCreate(SQLModel):
    email: str
    username: str
    address: str
    password: str

class UserRead(SQLModel):
    id: int
    email: str
    username: str
    address: str

class UserLogin(SQLModel):
    # to do ?
    username: str
    password: str

# to do
# classUserUpdate(SQLModel):