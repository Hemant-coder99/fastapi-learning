from pydantic_settings import BaseSettings

import os

print("Current directory:", os.getcwd())
print("Env file exists:", os.path.exists(".env"))


class settings(BaseSettings):
    database_hostname:str
    database_port:str
    database_password:str
    database_name:str
    database_username:str
    secret_key:str
    algorithm:str
    access_token_expire_minutes:int

    class Config:
        env_file=".env"

setting=settings()