from fastapi import FastAPI
from . import models 
from .database import engine
from .routers import post,user,auths,vote
from .configs import setting

print(setting.database_username)



models.Base.metadata.create_all(bind=engine)

app = FastAPI()

        
app.include_router(user.router)
app.include_router(post.router)
app.include_router(auths.router)
app.include_router(vote.router)




