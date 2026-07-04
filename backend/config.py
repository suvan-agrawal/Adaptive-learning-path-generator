import os
from dotenv import load_dotenv

load_dotenv()  # reads your .env file into os.environ

class Config:
    DATABASE_URL = os.getenv("DATABASE_URL")
    SECRET_KEY   = os.getenv("SECRET_KEY")
    GROK_API_KEY = os.getenv("GROK_API_KEY")