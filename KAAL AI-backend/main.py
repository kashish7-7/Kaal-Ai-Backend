from fastapi import FastAPI
from api.chat import router as chat_router
from api.donate import router as donate_router
from api.events import router as events_router
from api.meditation import router as meditation_router

app = FastAPI(title="KAAL AI")

app.include_router(chat_router, prefix="/api")
app.include_router(donate_router, prefix="/api")
app.include_router(events_router, prefix="/api")
app.include_router(meditation_router, prefix="/api")

@app.get("/")
def health():
    return {"status": "KAAL-AI Backend Active"}

