# main.py
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello World"}

# main.py (在現有程式碼下方添加)
from fastapi import FastAPI

app = FastAPI()


@app.get("/songs/{song_id}")
async def get_song(song_id: int):
    return {"song_id": song_id}