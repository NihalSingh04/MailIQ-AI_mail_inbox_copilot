import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes.api import router as api_router

# Allow OAuth over HTTP during development
os.environ["OAUTHLIB_INSECURE_TRANSPORT"] = "1"


app = FastAPI(
    title="MailIQ API",
    description="AI-powered Gmail Intelligence Platform",
    version="1.0.0",
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",  # React (Vite)
        "http://localhost:8501",  # Streamlit (optional)
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(api_router)


@app.get("/")
def root():
    return {
        "application": "MailIQ",
        "status": "running",
        "version": "1.0.0",
    }