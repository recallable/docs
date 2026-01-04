from fastapi import APIRouter

goods = APIRouter()


@goods.post("/user/login")
def user_login():
    return {"user": "login"}


@goods.post("/user/reg")
def user_reg():
    return {"user": "reg"}

