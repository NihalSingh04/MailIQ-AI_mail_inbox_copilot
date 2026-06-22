from fastapi import FastAPI
from starlette.middleware.sessions import SessionMiddleware
import os


os.environ["OAUTHLIB_INSECURE_TRANSPORT"] = "1"

from routes.inbox import router as inbox_router
from routes.search import router as search_router
from routes.digest import router as digest_router

app = FastAPI(
    title="AI Inbox Copilot",
    version="1.0.0"
)

app.add_middleware(
    SessionMiddleware,
    secret_key="a_secret_key"
)

app.include_router(inbox_router)
app.include_router(search_router)
app.include_router(digest_router)


@app.get("/")
def home():
    return {
        "message": "AI Inbox Copilot Running"
    }