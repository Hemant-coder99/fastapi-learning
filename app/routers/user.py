from fastapi import FastAPI,Response,status,HTTPException,Depends,APIRouter
from .. import models , schemas ,utils
from ..database import engine, get_db
from sqlalchemy.orm import Session

router=APIRouter(
    prefix="/user",
    tags=['user']
)

#for registration 
@router.post("/",status_code=status.HTTP_201_CREATED,response_model=schemas.userout)
def registration(user:schemas.userCreated,db:Session=Depends(get_db)):
    hashed_password=utils.hash(user.password)
    user.password=hashed_password
    new_user=models.user(**dict(user))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

#get user by id
@router.get("/{id}",response_model=schemas.userout)
def getuser(id:int,db:Session=Depends(get_db)):
    user_detail=db.query(models.user).filter(models.user.id==id).first()

    if not user_detail:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"user with the id {id} not found")
    return user_detail