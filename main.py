import asyncio
import random
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pathlib import Path

app = FastAPI()

BASE_DIR = Path(__file__).parent
IMG_DIR = BASE_DIR / "img"

@app.get("/img/{n}")
async def get_image(n: int):
    img_path = IMG_DIR/f'{n}.png'
    print('asked for',img_path)
    if not img_path.exists():
        raise HTTPException(status_code=404, detail="image not found")
    delay = random.randint(3,9)
    await asyncio.sleep(3)
    return FileResponse(img_path)
  
