from fastapi import FastAPI
import uvicorn
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi import Request

# 创建 FastAPI 应用实例
app = FastAPI()
@app.middleware("http")
async def m2(request: Request, call_next):
    # 请求代码块
    print("m2 request")
    wlist =['/login','/register']
    print(request.url)
    if request.url not in wlist:
        return JSONResponse({
            "user": "current user"
        })
        
    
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



# 定义一个简单的路由
@app.post("/")
def read_root():
    return {"Hello": "World2222"}
    
    
if __name__ == '__main__':
    uvicorn.run("test:app", host="127.0.0.1", port=8005,  reload=True)