from sqlalchemy import Column, Integer, String,ForeignKey, Table
from backend.app.db.base import Base

playlist_songs = Table(
    "playlist_songs",
    Base.metadata,
    Column("playlist_song_id", Integer, ForeignKey("playlist_song.id")),
    Column("song_id", Integer, ForeignKey("song.id")),
)

class Playlist(Base):
    __tablename__ = "playlist"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    user_id = Column(Integer, ForeignKey("user.id"))