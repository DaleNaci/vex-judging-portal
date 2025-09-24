from fastapi import APIRouter

router = APIRouter()

@router.get("/judges/hello")
def judges_hello():
    return {"message": "Hello, Judge"}