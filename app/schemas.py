import pydantic
from pydantic import BaseModel , EmailStr , conint
from typing import Optional

class PostBase(BaseModel):

    title: str
    content: str
    publish: bool = True
    #owner : UserResponse

class UserResponse(BaseModel):
    id : int
    email : EmailStr

    class Config:
        orm_mode = True 

class PostCreate(PostBase):
    pass

class PostResponse(PostBase):
    id : int
    owner_id : int
    owner : UserResponse

    class Config:
        orm_mode = True

class PostVote(BaseModel):
    Post : PostResponse
    votes : int 
    class Config:
        orm_mode = True      

class UserCreate(BaseModel):
    email : EmailStr
    password : str

   


from pydantic import BaseModel

class UserLogin(BaseModel):
    email: str
    password: str      

class Token(BaseModel):
    access_token: str
    token_type: str  

class TokenData(BaseModel):
    id: Optional[int] = None      

class Vote(BaseModel):
    post_id: int
    dir: conint(le=1)  