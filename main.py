from fastapi import FastAPI
from routers.auth_router import router

app = FastAPI()

app.include_router(router,prefix="/auth ",tags=["login and registration"])
app.include 