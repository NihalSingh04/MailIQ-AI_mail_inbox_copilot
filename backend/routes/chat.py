from fastapi import APIRouter

router = APIRouter(
    prefix="/chat",
    tags=["Digest"]
)


@router.post("/")
def chat():
    return {
        "message": "Digest endpoint coming soon"
    }