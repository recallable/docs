from fastapi import FastAPI
import uvicorn
from tortoise.contrib.fastapi import register_tortoise
from config.settings import TORTOISE_ORM
import time
from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from models.models import *


from views import user, goods,api_student

app = FastAPI()


@app.middleware("http")
async def m2(request: Request, call_next):
    # 请求代码块
    print("m2 request")
    # wlist =['/login','/register']
    # print(request.url)
    # if request.url not in wlist:
    #     return JSONResponse({
    #         "user001": "current user"
    #     })
        
    
    response = await call_next(request)
    # 响应代码块
    response.headers["author"] = "moluo"
    print("m2 response")
    return response


# 定义允许跨域请求的来源列表
origins = [
    "http://localhost",
    "http://localhost:5173",
    # 可以添加更多允许的域名，如生产环境域名
    "https://yourproductiondomain.com"
]

# 添加 CORS 中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  # 允许的来源列表
    allow_credentials=True,  # 允许携带凭证（如 cookies）
    allow_methods=["*"],  # 允许的 HTTP 方法，* 表示允许所有方法
    allow_headers=["*"],  # 允许的 HTTP 请求头，* 表示允许所有头
)

@app.post("/")
def get_user():
    # time.sleep(3)
    print("get_user函数执行")
    return {
        "use22222r": "current user"
    }


# 该方法会在fastapi启动时触发，内部通过传递进去的app对象，监听服务启动和终止事件
# 当检测到启动事件时，会初始化Tortoise对象，如果generate_schemas为True则还会进行数据库迁移
# 当检测到终止事件时，会关闭连接
register_tortoise(
    app,
    config=TORTOISE_ORM,
    # generate_schemas=True,  # 如果数据库为空，则自动生成对应表单，生产环境不要开
    # add_exception_handlers=True,  # 生产环境不要开，会泄露调试信息
)





app.include_router(user, prefix="/user", tags=["第一章节：用户中心接口", ])
app.include_router(goods, prefix="/goods", tags=["第二章节：商品模块", ])
app.include_router(api_student, prefix="/stu", tags=["第二章节：商品模块", ])

if __name__ == '__main__':
    uvicorn.run("main:app", host="127.0.0.1", port=8007,  reload=True)

