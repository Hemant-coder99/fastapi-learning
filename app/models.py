from sqlalchemy import Column ,Integer,String,Boolean,DateTime,ForeignKey
from sqlalchemy.sql.expression import text
from .database import Base
from sqlalchemy.orm import relationship


class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer,primary_key=True,nullable=False)
    title=Column(String,nullable=False)
    content=Column(String,nullable=False)
    published=Column(Boolean,default=True)
    created_at = Column(DateTime(timezone=True), server_default=text('now()'))
    owner_id=Column(ForeignKey("users.id",ondelete="CASCADE"),nullable=True)

    owner=relationship("user")

class user(Base):
    __tablename__ ="users"

    id = Column(Integer,primary_key=True,nullable=False)
    email=Column(String,nullable=False,unique=True)
    password=Column(String,nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=text('now()'))
    
class vote(Base):
    __tablename__="votes"

    user_id=Column(Integer,ForeignKey("users.id",ondelete="CASCADE"),primary_key=True)
    post_id=Column(Integer,ForeignKey("posts.id",ondelete="CASCADE"),primary_key=True)
    

