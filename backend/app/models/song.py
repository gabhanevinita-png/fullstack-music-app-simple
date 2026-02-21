from sqlalchemy import column, Integer, String, ForeignKey, Column
from backend.app.db.base import Base

class song(Base):
    __tablename__ = "song"
    id = Column(Integer, primary_key=True)
    title = Column(String)
    file_path = Column(String)
    user_id = Column(Integer, ForeignKey('user.id'))
