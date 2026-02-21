from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import app.core.config

from backend.app.core.config import DATABASE_URL

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)