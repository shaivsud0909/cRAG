import json
from models.schema import user
from  auth.jwt_handler import SECRET_KEY,ALGORITHM,create_token,verify_token
from jose import jwt
from fastapi import HTTPException

async def hello():
    return {"message": "Hello, World!"}


async def creating_user(user: user):
    # Read existing data converting json to pyhton object
    try:
        with open("res.json", "r") as f:
            data = json.load(f)
    except FileNotFoundError:
        data = []

    # Add new user
    data.append(user.dict()) #Converts the model into a Python dictionary

    # Save updated data
    with open("res.json", "w") as f:
        json.dump(data, f, indent=2)

    return {"message": "success"}



async def login_user(user: user):

    try:
        with open("res.json", "r") as f:
            data = json.load(f)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="No users found")

    # check credentials
    for u in data:
        if u["username"] == user.username and u["password"] == user.password:

            token_data = {"username": user.username}

            token=create_token(token_data)

            return {
                "message": "login successful",
                "access_token": token
            }

    raise HTTPException(status_code=401, detail="Invalid credentials")
