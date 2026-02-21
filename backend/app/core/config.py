# this file is used to read .env
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")#tell me database address
SECRET_KEY = os.getenv("SECRET_KEY")#tell me secret passwords
ALGORITHM = "HS256"# how is the token protected