from fastapi import FastAPI
from songs import Song, SongRequest

app = FastAPI()

SONGS = [Song(title="True", artist="Spandau Ballet", rating=5, song_id=1),
         Song(title="Gold", artist="Spandau Ballet", rating=4, song_id=2),
         Song(title="Night Drive", artist="Rob Simonsen", rating=5, song_id=3),
         Song(title="Hip to be Square", artist="Huey Lewis & The News", rating=4, song_id=4),
         Song(title="The Power of Love", artist="Huey Lewis & The News", rating=4, song_id=5),
         Song(title="The Power of Love", artist="Frankie Goes to Hollywood", rating=3, song_id=6)]


@app.get("/")
async def get_root():
    return "Welcome to the Music Library!"


@app.get("/songs")
async def get_all_songs():
    return SONGS


@app.post("/create_song")
async def create_song(song_request: SongRequest):
    new_song = Song(**song_request.model_dump())
    new_song.song_id = len(SONGS) + 1
    SONGS.append(new_song)
