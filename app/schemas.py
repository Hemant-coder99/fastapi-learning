from pydantic import BaseModel ,EmailStr,Field
from datetime import datetime,date
from typing import Optional
from pydantic import BaseModel, ConfigDict

#for pydantic 

class PostBase(BaseModel):
    title:str
    content:str
    published:bool=True
    
    
class PostCreate(PostBase):
    
    pass

class userout(BaseModel):
    id:int
    email:str
    created_at:datetime


    class Config:
        orm_mode=True  
        
class Post(PostBase):
    id: int
    created_at: datetime
    owner_id:int
    owner:userout
   
    

    class Config:
        orm_mode = True

class postout(BaseModel):
    Post:Post
    votes:int
    model_config = ConfigDict(from_attributes=True)

class userCreated(BaseModel):
    
    email:EmailStr
    password:str
    


      

class login(BaseModel):
    email:EmailStr
    password:str

class Token(BaseModel):
    Token:str
    Token_type:str    

class TokenData(BaseModel):
    id:Optional[int]=None


class vote(BaseModel):
    post_id:int
    dir: int = Field(ge=0, le=1)
    