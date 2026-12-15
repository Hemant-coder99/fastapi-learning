from passlib.context import CryptContext

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto",
    bcrypt__rounds=12
)
def hash(password:str):
    return pwd_context.hash(password)

def verifylogin(plain_password,hashed_password):
    return pwd_context.verify(plain_password,hashed_password)