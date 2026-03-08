from fastapi import APIRouter,Depends
from auth.jwt_handler import verify_token

router = APIRouter()

router.post("/chat",dependencies=[Depends(verify_token)])(chat)