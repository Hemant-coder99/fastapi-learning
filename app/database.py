from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import psycopg2
import time
from . configs import setting

SQLALCHEMY_DATABASE_URL=f'postgresql://{setting.database_username}:{setting.database_password}@{setting.database_hostname}:{setting.database_port}/{setting.database_name}'

engine=create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)




Base=declarative_base()


def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()


#just for documentation 
# while True:
#     try:
#         conn=psycopg2.connect(host="localhost",
#     database="fastapi",
#     user="postgres",
#     password="bahubali@1928",
#     port="5432")
#         cur=conn.cursor()
        
#         print("Database connected successfully")
#         break
        

#     except Exception as error:
#         print("unable to connect")
#         print("error is : ",error)
#         time.sleep(2)
