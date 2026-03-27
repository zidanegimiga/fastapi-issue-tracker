from fastapi import APIRouter

router = APIRouter(
    prefix="/api/v1/issues",
    tags=["issues"],
    responses={404: {"description": "Not found"}},
)


@router.get("/")
def get_issues():
    return {"message": "Hello World"}