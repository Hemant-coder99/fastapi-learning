from jose import JWTError,jwt
from datetime import datetime,timedelta,timezone
from . import schemas,models,database
from fastapi import Depends,status,HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from .configs import setting

oauth2_schemas=OAuth2PasswordBearer(tokenUrl='login')

SECRET_KEY=setting.secret_key
ALGORITHM=setting.algorithm
ACCESS_TOKEN_EXPIRE_MINUTES=setting.access_token_expire_minutes

def create_access_token(data:dict):
    to_encode=data.copy()

    expire=datetime.now(timezone.utc)+timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp":expire})
    encoded_token=jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
    return encoded_token

def verify_access_token(token:str,credential_exception):
    try:
        payload=jwt.decode(token,SECRET_KEY,algorithms=ALGORITHM)
        id:str=payload.get("user_id")
        if id is None:
            raise credential_exception
        token_data=schemas.TokenData(id=id)
    except JWTError:
        raise credential_exception
    return token_data

def get_current_user(token:str=Depends(oauth2_schemas),db:Session=Depends(database.get_db)):
    credential_exception=HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail=f"Could not validate credentials",headers={"WWW-Authenticate":"Bearer"})
    tokendata=verify_access_token(token,credential_exception)
    current_user=db.query(models.user).filter(models.user.id==tokendata.id).first()
    return current_user




