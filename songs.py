from typing import Optional
from pydantic import BaseModel, Field


class Song:
    """Class to represent a song"""
    title: str
    artist: str
    year: int
    rating: int
    song_id: Optional[int] = None

    def __init__(self,
                 title,
                 artist,
                 rating,
                 song_id):
        self.title = title
        self.artist = artist
        self.rating = rating
        self.song_id = song_id

    def __str__(self):
        return f'{self.title} {self.artist} {self.rating} {self.song_id}'

    def __getitem__(self):
        return Song(self.title, self.artist, self.rating, self.song_id)


class SongRequest(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    artist: str = Field(min_length=1, max_length=200)
    rating: int = Field(gt=0, lt=6)
    song_id: Optional[int] = None


