from fastapi import FastAPI,Response,status,HTTPException,Depends,APIRouter
from sqlalchemy.orm import Session
from ..database import engine, get_db
from .. import models , schemas ,utils,database,oauth2
from fastapi.security.oauth2 import OAuth2PasswordRequestForm


router=APIRouter(
    prefix="/login",
    tags=['login']
)

@router.post("/")
def login(login_credentials:OAuth2PasswordRequestForm=Depends(),db:Session=Depends(get_db)):
    User=db.query(models.user).filter(models.user.email==login_credentials.username).first()

    if not User:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Invalid credentails")
    if not utils.verifylogin(login_credentials.password,User.password):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Invalid credentails")
    access_token=oauth2.create_access_token(data={"user_id":User.id})
    return {"Token":access_token, 
            "Token_type":"bearer"}