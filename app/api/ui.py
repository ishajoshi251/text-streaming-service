from fastapi import APIRouter
from fastapi.responses import HTMLResponse
from pathlib import Path

router = APIRouter()

@router.get("/", response_class=HTMLResponse)
async def home():
    html_path = Path("app/static/index.html")
    return html_path.read_text()
