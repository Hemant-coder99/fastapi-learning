from fastapi import FastAPI,Response,status,HTTPException,Depends
from fastapi.params import Body

from random import randrange
import psycopg2
import time
from . import models , schemas ,utils
from sqlalchemy.orm import Session
from .database import engine, get_db
from .routers import post,user,auths



models.Base.metadata.create_all(bind=engine)

app = FastAPI()

    

while True:
    try:
        conn=psycopg2.connect(host="localhost",
    database="fastapi",
    user="postgres",
    password="bahubali@1928",
    port="5432")
        cur=conn.cursor()
        
        print("Database connected successfully")
        break
        

    except Exception as error:
        print("unable to connect")
        print("error is : ",error)
        time.sleep(2)


    
@app.get("/")
def read_root():
    return {"Hello": "ram"}

#argument passing
my_posts=[{"title":"title no 1" , "content":"i love pizza" ,"id":1},{"title":"title no 2","content":"i love roti","id":2}]
@app.get("/posts")
def get_post(db:Session=Depends(get_db)):
    # cur.execute("""SELECT * FROM posts;""")
    # post=cur.fetchall()
    post=db.query(models.Post).all()
    
    return {"data": post}


@app.get("/items/{item_id}/{q}")
def read_item(item_id: int, q: str ):
    return {"item_id": item_id, "q": q}


    
app.include_router(user.router)
app.include_router(post.router)
app.include_router(auths.router)




