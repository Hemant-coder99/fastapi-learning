from fastapi import FastAPI,Response,status,HTTPException,Depends,APIRouter
from .. import models , schemas ,utils,oauth2
from ..database import engine, get_db
from sqlalchemy.orm import Session
from sqlalchemy import func
from fastapi.params import Body
from typing import Optional


router=APIRouter(
    prefix="/post",
    tags=['posts']
)

@router.post("/try",status_code=status.HTTP_201_CREATED)
def create_post(datafrompost : dict=Body(...)):
    print(datafrompost)
    return {"Message received": f"the title is {datafrompost["title"]} and the scontent is {datafrompost["content"]}  "}

@router.post("/",status_code=status.HTTP_201_CREATED,response_model=schemas.Post)
def create_post(post:schemas.PostCreate,db:Session=Depends(get_db),current_user: models.user =Depends(oauth2.get_current_user)):
    # cur.execute("""INSERT INTO posts (title,content) VALUES (%s,%s) RETURNING *""",(post.title,post.content))
    # new_post=cur.fetchone()
    # conn.commit()
    #sqlalchemy
    # new_post=models.Post(title=post.title,content=post.content,published=post.published)
    
    new_post=models.Post(**dict(post),owner_id = current_user.id)
    db.add(new_post)
    db.commit()
    
    db.refresh(new_post)
    
    return  new_post
    
# def get_data(id):
#     # for p in my_posts:
#     #     if p["id"]==id:
#     #        return p
#     cur.execute("""SELECT * FROM posts WHERE id=%s""",(str(id)))
#     post=cur.fetchone()
#     return post
#
@router.get("/all",response_model=list[schemas.postout])
def get_essential(db:Session=Depends(get_db),current_user: models.user =Depends(oauth2.get_current_user),limit:int=10,skip:int=0,search:Optional[str]=""):
    # cur.execute("""SELECT * FROM posts;""")
    # post=cur.fetchall()
    
    # post=db.query(models.Post).filter(models.Post.title.contains(search)).limit(limit).offset(skip).all()
    
    
    result=db.query(models.Post,func.count(models.vote.post_id).label("votes")).join(models.vote,models.vote.post_id==models.Post.id,isouter=True).group_by(models.Post.id).filter(models.Post.title.contains(search)).limit(limit).offset(skip).all()
    
    
    return  result
#
@router.get("/{id}",response_model=schemas.postout)
def get_post(id:int,response=Response,db:Session=Depends(get_db),current_user: models.user =Depends(oauth2.get_current_user)):
    # cur.execute("""SELECT * FROM posts WHERE id=%s""",(str(id)))
    # post=cur.fetchone()

    #sqlalchemy
    # post=db.query(models.Post).filter(models.Post.id== id).first()
    post=db.query(models.Post,func.count(models.vote.post_id).label("votes")).join(models.vote,models.vote.post_id==models.Post.id,isouter=True).group_by(models.Post.id).filter(models.Post.id== id).first()
    
    
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="not found")
        # response.status_code=status.HTTP_404_NOT_FOUND
        # return {"message ":"not found"}

    
    return  post



# def find_index(id:int):
#     for index,item in enumerate(my_posts):
#         if item["id"]==id:
#             return index
@router.get("/delete/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id:int,db:Session=Depends(get_db),current_user: models.user =Depends(oauth2.get_current_user)):
    # index=find_index(id)
    # cur.execute("""DELETE FROM posts WHERE id=%s RETURNING *""",(str(id)))
    # deleted_post=cur.fetchone()
    # conn.commit()
    print(current_user.email)
    print(type(current_user))
    post_query=db.query(models.Post).filter(models.Post.id==id)

    post=post_query.first()
    if post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="this id doesn't exist")
    if post.owner_id !=current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Unauthorized")
    # del my_posts[int(index)]
    # print(my_posts)
    post_query.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.put("/update/{id}")
def update_post(id:int,post:schemas.PostCreate,db:Session=Depends(get_db),current_user: models.user =Depends(oauth2.get_current_user)):
    # cur.execute("""UPDATE posts SET title=%s,content=%s WHERE id=%s RETURNING *""",(post.title,post.content,str(id)))
    # updated_post=cur.fetchone()
    # conn.commit()
    
    post_query=db.query(models.Post).filter(models.Post.id==id)

    # index=find_index(id)
    postt=post_query.first()
   
    
    if postt==None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="this id doesn't exist")

    if postt.owner_id !=current_user.id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Unauthorized")
    
    post_query.update(dict(post),synchronize_session=False)
    db.commit()
    # up_post=dict(post)
    # up_post["id"]=id
    # my_posts[index]=up_post
    
    return {"message":"successful"}