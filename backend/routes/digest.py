from fastapi import APIRouter

router = APIRouter(
    prefix="/digest",
    tags=["Digest"]
)


@router.get("/")
def digest():
    return {
        "message": "Digest endpoint coming soon"
    }