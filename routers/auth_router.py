from fastapi import APIRouter,Depends
from services.auth_operation import hello,creating_user,login_user
from auth.jwt_handler import verify_token


router = APIRouter()

router.post("/login")(login_user)
router.post("/create_user")(creating_user)
router.get("/hello",dependencies=[Depends(verify_token)])(hello)
