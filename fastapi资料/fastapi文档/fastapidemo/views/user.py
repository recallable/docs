from fastapi import APIRouter
from typing import Union

user = APIRouter()


@user.get("/shop/food")
def shop_food():
    
    return {"shop": "food"}


@user.get("/shop/bed")
def shop_food():
    return {"shop": "bed"}

@user.get("/detail/{user_id}")
def get_user(user_id):
    print(user_id, type(user_id))
    return {"user_id": user_id}


@user.get("/jobs/{kd}")
async def search_jobs(kd: str, city: int, xl: Union[str, None] = None):  # 有默认值即可选，否则必选
    if city or xl:
        return {"kd": kd, "city": city, "xl": xl}
    return {"kd": kd}