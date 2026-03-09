from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"status": "ok", "service": "FaceSwap AI API"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

@app.get("/templates")
async def templates():
    return {"templates": [
        {"id": "hero", "name": "Kahraman", "emoji": "🦸"},
        {"id": "hist", "name": "Tarihi", "emoji": "🎨"},
        {"id": "movie", "name": "Film Yıldızı", "emoji": "🎬"},
        {"id": "sport", "name": "Olimpiyat", "emoji": "🏅"},
        {"id": "anime", "name": "Anime", "emoji": "⚡"},
        {"id": "royal", "name": "Kraliyet", "emoji": "👑"},
        {"id": "space", "name": "Astronot", "emoji": "🚀"},
        {"id": "zombie", "name": "Zombie", "emoji": "🧟"},
        {"id": "robot", "name": "Robot", "emoji": "🤖"}
    ]}

@app.post("/swap/photo")
async def swap_photo():
    return {
        "success": True,
        "message": "Demo modu - SwapFace API key eklenince gerçek swap çalışır",
        "result_image": None
    }