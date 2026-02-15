from fastapi import FastAPI
from app.api.stream import router as stream_router
from app.api.ui import router as ui_router

app = FastAPI(title="Text Streaming Backend")

app.include_router(ui_router)
app.include_router(stream_router)
