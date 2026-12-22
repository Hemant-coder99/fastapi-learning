from fastapi import FastAPI,Response,status,HTTPException,Depends,APIRouter
from .. import database,models,schemas,oauth2
from sqlalchemy.orm import Session

router=APIRouter(
    prefix="/vote",
    tags=['vote']

)
@router.get("/",status_code=status.HTTP_201_CREATED)
def Vote(vote:schemas.vote,db:Session=Depends(database.get_db),current_user:models.user=Depends(oauth2.get_current_user)):

    post=db.query(models.Post).filter(models.Post.id==vote.post_id).first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id:{vote.post_id} doesn't exist") 

    vote_query=db.query(models.vote).filter(models.vote.post_id==vote.post_id,models.vote.user_id==current_user.id)
    vote_found=vote_query.first()
    if (vote.dir==1):
        if vote_found:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail=f"user {current_user.id} have already vote on this post {vote.post_id} ")
        new_vote=models.vote(post_id=vote.post_id,user_id=current_user.id)
        db.add(new_vote)
        
        db.commit()
        db.refresh(new_vote)
        return {"message":"successful"}
        
    else:  
        if not vote_found:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"vote doesn't exist ") 
        vote_query.delete(synchronize_session=False)
        db.commit()
        return {"message":"successful"}   