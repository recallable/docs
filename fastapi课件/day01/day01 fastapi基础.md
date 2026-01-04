### 一、初识fastapi

#### 1.1 介绍

FastAPI 是一个用于构建 API 的现代、快速（高性能）的 web 框架，使用 Python 并基于标准的 Python 类型提示。

关键特性:

- **快速**：可与 **NodeJS** 和 **Go** 并肩的极高性能（归功于 Starlette 和 Pydantic）。最快的 Python web 框架之一
- **高效编码**：提高功能开发速度约 200％ 至 300％。*
- **更少 bug**：减少约 40％ 的人为（开发者）导致错误。*
- **智能**：极佳的编辑器支持。处处皆可自动补全，减少调试时间。
- **简单**：设计的易于使用和学习，阅读文档的时间更短。
- **简短**：使代码重复最小化。通过不同的参数声明实现丰富功能。bug 更少。
- **健壮**：生产可用级别的代码。还有自动生成的交互式文档。
- **标准化**：基于（并完全兼容）API 的相关开放标准：[OpenAPI](https://github.com/OAI/OpenAPI-Specification) (以前被称为 Swagger) 和 [JSON Schema](https://json-schema.org/)。

#### 1.2 Fastapi底层实现原理

1. 核心依赖库
FastAPI 并非从零构建，而是基于两个关键库：
Starlette：负责处理 HTTP 协议、路由匹配、异步请求处理等底层网络操作，是 FastAPI 的 "骨架"。
Pydantic：提供数据验证和类型提示功能，确保输入输出数据符合预期格式。
这两个库的组合，让 FastAPI 同时具备了异步性能和强类型验证能力。
2. 路由匹配机制
路由注册：通过装饰器（如 @app.get("/")）注册路由时，FastAPI 会将路径、HTTP 方法、处理函数等信息存储在内部的路由表中。
匹配逻辑：当请求到达时，Starlette 的路由系统会根据请求的路径和方法，从路由表中快速匹配对应的处理函数。
顺序优先级：路由按注册顺序匹配，更具体的路径（如 /users/me）会优先于含参数的通用路径（如 /users/{id}）。
3. 数据解析与验证
类型提示的利用：FastAPI 会解析函数参数的类型提示（如 item_id: int），并自动完成：
路径参数、查询参数、请求头的提取与类型转换。
基于 Pydantic 模型的请求体验证（自动检查字段类型、必填项等）。
错误处理：若数据不符合预期（如将字符串传给 int 类型参数），会自动返回结构化的错误信息（422 Unprocessable Entity）。
4. 异步支持
异步处理：FastAPI 原生支持异步函数（async def），可直接运行在 ASGI 服务器（如 Uvicorn）上，无需通过线程池适配。
性能优势：对于 IO 密集型操作（如数据库查询、网络请求），异步处理能显著提高并发能力，避免线程阻塞。
兼容性：同时支持同步函数（def），内部会自动通过线程池处理，兼顾旧代码迁移需求。
5. 自动文档生成
OpenAPI 规范：FastAPI 会根据路由定义、类型提示和 Pydantic 模型，自动生成符合 OpenAPI 规范的接口文档数据。
交互式文档：内置 Swagger UI（/docs）和 ReDoc（/redoc），通过解析 OpenAPI 数据动态生成可视化文档，支持在线调试。
6. 中间件与生命周期
中间件机制：基于 Starlette 的中间件系统，可在请求处理前后插入自定义逻辑（如日志记录、认证校验）。
生命周期管理：通过 startup 和 shutdown 事件，可在应用启动 / 关闭时执行初始化（如数据库连接）和清理操作。
7. 依赖注入系统
依赖解析：FastAPI 的依赖注入系统允许将复用逻辑（如认证、数据库会话）声明为依赖项，自动注入到路由函数中。
嵌套依赖：支持多层依赖嵌套，框架会按依赖关系自动解析并缓存实例，提高代码复用性和测试便利性。
8. ASGI 协议
FastAPI 基于 ASGI（异步服务器网关接口）而非传统的 WSGI，这使其能够：
处理异步请求和 WebSocket。
支持 HTTP/2 和服务器推送等现代特性。
与 Uvicorn、Hypercorn 等高性能 ASGI 服务器配合，实现高并发处理。

~~~
http://jy.com
购买域名、服务器（19.168.1.1）-》dns解析服务把域名和服务器绑定-》访问http://jy.com-》通过dns解析查询服务器Ip地址-》ngnix服务器-》配制文件location指向项目-》wsgi启动项目-》入口文件-》路由{“name”：“/users”,"func":"index",'methods':['']},名称-函数-》中间件（process_reqeust,before_request）-》视图函数-》数据库-》返回中间件（response）-》ngnix返回页面
~~~



#### 1.3 Fastapi与django、flask的区别

1. 性能与并发

- **Django**：
  基于传统的 WSGI 协议，默认同步处理请求，并发能力较弱。虽可通过异步视图（Django 3.0+）和 ASGI 服务器提升性能，但并非原生设计。
- **Flask**：
  同样基于 WSGI，默认同步处理。可通过 gevent 等库实现协程并发，但本质仍是同步框架的扩展。
- **FastAPI**：
  基于 ASGI 协议，原生支持异步（`async def`），能高效处理大量并发请求（尤其 IO 密集型场景），性能接近 Node.js 和 Go 的水平。

2. 适用场景

- **Django**：
  适合开发完整的 Web 应用，如内容管理系统（CMS）、电商平台、后台管理系统等需要丰富功能的场景。
- **Flask**：
  适合小型项目、原型开发或需要高度定制化架构的场景，如简单网站、轻量 API 服务。
- **FastAPI**：
  专注于 API 开发，尤其适合需要高性能、异步支持、自动文档的场景，如微服务、前后端分离项目、数据接口服务等。

1. Django：全栈集成，内置「一站式」组件**

Django 遵循「内置电池」理念，核心组件全部内置，无需额外安装：

- **核心组件**：
  - **路由系统**：通过 `urls.py` 配置 URL 映射，支持路由分发（`include()`）。
  - **视图系统**：基于类视图（`View`）和函数视图，支持通用视图（`ListView`、`DetailView` 等）简化 CRUD 操作。
  - **ORM**：强大的对象关系映射，支持多种数据库（MySQL、PostgreSQL 等），无需手写 SQL。
  - **Admin 后台**：自动生成管理界面，支持模型数据的增删改查，可自定义字段和权限。
  - **认证与权限**：内置用户系统（`User` 模型）、会话管理、密码哈希，支持基于角色的权限控制（`Permission` 类）。
  - **表单处理**：`forms.Form` 和 `ModelForm` 用于数据验证和 HTML 表单生成。
  - **模板引擎**：内置 Jinja2 风格模板，支持模板继承、变量渲染。
  - **中间件**：请求 / 响应处理的钩子机制（如 `AuthenticationMiddleware`、`CsrfViewMiddleware`）。
  - **安全特性**：自动防御 CSRF、XSS、SQL 注入，内置 CSP 支持。
- **扩展组件**（官方或主流第三方）：
  - `django-rest-framework`：构建 RESTful API 的扩展，提供序列化、认证、限流等功能。
  - `django-filter`：复杂查询过滤。
  - `django-cors-headers`：跨域资源共享支持。

2. Flask：微框架核心 + 扩展生态

Flask 仅提供最基础的核心功能，其余组件需通过第三方扩展实现，灵活性极高：



- **核心组件**（框架自带）：
  - **路由系统**：通过 `@app.route()` 装饰器定义路由，支持动态 URL 和请求方法指定。
  - **请求 / 响应处理**：`request` 对象获取请求数据，`response` 对象处理响应。
  - **模板引擎**：内置 Jinja2 模板，支持模板继承和上下文变量。
  - **上下文管理**：应用上下文（`current_app`）和请求上下文（`g` 对象）。
  - **错误处理**：`@app.errorhandler()` 装饰器捕获异常。
- **关键扩展组件**（需手动安装）：
  - **认证与权限**：`Flask-Login`（用户会话管理）、`Flask-Security`（角色权限）。
  - **表单处理**：`WTForms` + `Flask-WTF`（数据验证和 CSRF 保护）。
  - **数据库**：`Flask-SQLAlchemy`（ORM）、`Flask-MongoEngine`（MongoDB 支持）。
  - **API 开发**：`Flask-RESTful`、`Flask-RESTX`（支持 Swagger 文档）。
  - **中间件与钩子**：`before_request`、`after_request` 装饰器（类似中间件）。
  - **限流与缓存**：`Flask-Limiter`（接口限流）、`Flask-Caching`（缓存支持）。

3. FastAPI：API 聚焦，现代组件集成

FastAPI 专为 API 设计，核心组件围绕数据验证、异步处理和文档生成：

- **核心组件**（框架自带）：
  - **路由系统**：基于 Starlette 的路由，支持路径参数、查询参数、请求体自动解析。
  - **数据验证**：依赖 Pydantic 模型，自动校验请求数据类型和格式。
  - **异步支持**：原生支持 `async def` 视图函数，兼容 ASGI 服务器（Uvicorn）。
  - **自动文档**：内置 Swagger UI（`/docs`）和 ReDoc（`/redoc`），零配置生成 API 文档。
  - **依赖注入**：强大的依赖系统，支持共享逻辑（如认证、数据库连接）的复用。
  - **安全工具**：内置 OAuth2、JWT 认证支持，无需额外扩展。
  - **中间件**：基于 Starlette 的中间件系统，可集成 CORS、日志等功能。
- **常用扩展组件**：
  - **数据库**：`SQLAlchemy`（同步 ORM）、`asyncpg`（异步 PostgreSQL 驱动）。
  - **模板与全栈**：需配合 `Jinja2` 或 `Starlette` 的模板系统（非核心场景）。
  - **限流**：`slowapi`（结合 `limits` 库实现接口限流）。
  - **部署工具**：`hypercorn`（ASGI 服务器）、`fastapi-utils`（开发工具集）。

#### 1.4 安装

~~~
pip install fastapi
~~~

你还会需要一个 ASGI 服务器，生产环境可以使用

~~~
pip install "uvicorn[standard]"
~~~

#### 1.5  helloword案例

- 创建一个 `main.py` 文件并写入以下内容:

  ~~~python
  import uvicorn
  from fastapi import FastAPI
  app = FastAPI()
  
  @app.get("/")
  def read_root():
      return {"Hello": "World"}
      
  if __name__ == '__main__':
      uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
  ~~~
  
- 异步函数（添加 `async`）

  ~~~python
  import uvicorn
  from fastapi import FastAPI
  import asyncio  # 异步库
  
  app = FastAPI()
  
  # 异步函数：有 async
  @app.get("/")
  async def async_endpoint():
      # 模拟异步阻塞操作（如异步数据库查询）
      await asyncio.sleep(10)  # 不会阻塞事件循环，1 秒内可处理其他请求
      return {"message": "异步操作完成"}
  if __name__ == '__main__':
      uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
  ~~~
  

执行时，`await asyncio.sleep(1)` 会暂停当前协程，释放事件循环去处理其他请求，1 秒后再恢复执行。若同时有 10 个请求，总耗时约 1 秒（并发处理）

在 FastAPI 中，视图函数（路由处理函数）是否添加 `async` 关键字，决定了函数的执行方式和适用场景，核心区别体现在**是否支持异步 I/O 操作**以及**与 FastAPI 内部运行机制的配合**上。

- **不添加 `async`**：函数是**同步函数**（普通函数）。
  FastAPI 会在**线程池**中执行该函数，执行过程中若遇到阻塞操作（如数据库查询、网络请求），会阻塞当前线程，直到操作完成。
- **添加 `async`**：函数是**异步函数**（`coroutine` 协程）。
  FastAPI 会直接在**事件循环**中执行该函数，支持通过 `await` 关键字调用其他异步操作（如异步数据库驱动、异步 HTTP 客户端），执行过程中不会阻塞事件循环，可高效利用资源。
- 不添加 `async`：适合同步阻塞场景，依赖线程池执行，性能受限于阻塞操作。
- 添加 `async`：适合异步 I/O 场景，直接在事件循环中执行，可高效处理高并发请求

#### 1.6 自动生成api文档

访问 http://127.0.0.1:8000/docs可查看

### 二、请求响应

#### 1.1 基本路由定义

通过装饰器 `@app.method(path)` 定义路由，其中 `method` 是 HTTP 方法（如 `get`、`post` 等），`path` 是 URL 路径。

```python
from fastapi import FastAPI
app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World"}
```

#### 1.2  路径参数

可以在路径中定义参数，FastAPI 会自动解析并转换类型：

```python
@app.get("/items/{item_id}")
async def read_item(item_id: int):  # 自动将路径参数转换为int类型
    return {"item_id": item_id}
```

#### 1.3 查询参数

URL 中 `?` 后的参数会被自动识别为查询参数：

```python
@app.get("/items/")
async def read_item(skip: int = 0, limit: int = 10):  # 有默认值的可选参数
    return {"skip": skip, "limit": limit}
```

#### 1.4 请求体

对于 `POST`、`PUT` 等方法，可以使用 Pydantic 模型接收请求体：

~~~
axios.post('',{'name':'sdf','price':'','age':3})
~~~



```python
from pydantic import BaseModel

class UsersModel(BaseModel):
    name: str
    price: float
      age: int
        
  

@app.post("/items/")
async def create_item(item: UsersModel):  # 自动解析请求体为Item对象
    return {"item_name": item.name, "item_price": item.price}
```

#### 1.5 路由顺序

FastAPI 按定义顺序匹配路由，更具体的路由应放在前面：

```python
@app.get("/users/me")  # 更具体的路由放前面
async def read_user_me():
    return {"user_id": "the current user"}

@app.get("/users/{user_id}")  # 较通用的路由放后面
async def read_user(user_id: str):
    return {"user_id": user_id}
```

#### 1.6 包含其他路由

通过 `APIRouter` 可以模块化管理路由，并将其包含到主应用中：

创建一个子路由文件  views/users.py

~~~
from fastapi import APIRouter

router = APIRouter()

@router.get("/users/")
async def read_users():
    return ["Rick", "Morty"]
~~~

在主文件中导入注册

```python
from  views.users import router
app.include_router(router)  # 将路由包含到主应用
```

#### 1.7 路由标签和描述

可以为路由添加元数据，用于自动生成 API 文档：

```python
@app.get("/items/", tags=["items"], summary="获取项目列表")
async def read_items():
    """
    详细描述：
    - 这是获取项目列表的接口
    - 支持分页等功能
    """
    return [{"name": "Item 1"}, {"name": "Item 2"}]
```

#### 1.8 文件上传

```python
from fastapi import FastAPI, File, UploadFile
from typing import List

app = FastAPI()

# file: bytes = File()：适合小文件上传
@app.post("/files/")
async def create_file(file: bytes = File()):
    print("file:", file)
    return {"file_size": len(file)}


@app.post("/multiFiles/")
async def create_files(files: List[bytes] = File()):
    return {"file_sizes": [len(file) for file in files]}


# file: UploadFile：适合大文件上传

@app.post("/uploadFile/")
async def create_upload_file(file: UploadFile):
    with open(f"{file.filename}", 'wb') as f:
        for chunk in iter(lambda: file.file.read(1024), b''):
            f.write(chunk)

    return {"filename": file.filename}


@app.post("/multiUploadFiles/")
async def create_upload_files(files: List[UploadFile]):
    return {"filenames": [file.filename for file in files]}

```

#### 1.9 Reqeust对象

有些情况下我们希望能直接访问*Request*对象。例如我们在路径操作函数中想获取客户端的IP地址，需要在函数中声明**Request**类型的参数，FastAPI 就会自动传递 Request 对象给这个参数，我们就可以获取到 Request 对象及其属性信息，例如 header、url、cookie、session 等。

```python
from fastapi import Request


@app.get("/items")
async def items(request: Request):
    return {
        "请求URL：": request.url,
        "请求ip：": request.client.host,
        "请求宿主：": request.headers.get("user-agent"),
        "cookies": request.cookies,
    }
    
```

#### 1.10 请求静态文件

在 Web 开发中，需要请求很多静态资源文件（不是由服务器生成的文件），如 css/js 和图片文件等。

```python
from fastapi.staticfiles import StaticFiles

app = FastAPI()
app.mount("/static",StaticFiles(directory="static"))

```



### 三、依赖注入

#### 4.1什么是依赖注入？

FastAPI 的依赖注入系统是其核心特性之一，它提供了一种简洁、灵活的方式来管理代码中的依赖关系（如数据库连接、认证授权、日志记录等），并支持依赖的复用、嵌套和自动注入。

依赖注入（Dependency Injection）是一种设计模式，其核心思想是：** 一个对象不需要自己创建或查找它所依赖的对象，而是由外部容器（在这里是 FastAPI）负责将依赖传递给它 **。

在 FastAPI 中，依赖可以是函数、类或其他可调用对象，主要用于：

- 共享业务逻辑（如验证、数据库查询）
- 共享数据库连接
- 实现认证授权
- 处理请求前 / 后的逻辑

#### 4.2 依赖注入分页代码实现

~~~python
from fastapi import FastAPI, Depends, Query

app = FastAPI()

# 带参数的依赖：验证页码范围
def paginate(page: int = Query(1, ge=1), limit: int = Query(10, ge=1, le=100)):
  
    return {"page": page, "limit": limit, "offset": (page - 1) * limit}

# 使用带参数的依赖
@app.get("/products/")
async def list_products(pagination: dict = Depends(paginate)):
    #select * from   limit pagination.offset
    return {
        "products": ["product1", "product2"],
        "pagination": pagination
    }
    
if __name__ == '__main__':
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
~~~

### 四、中间件与CORS

#### 4.1、中间件

你可以向 **FastAPI** 应用添加中间件.

"中间件"是一个函数,它在每个**请求**被特定的路径操作处理之前,以及在每个**响应**之后工作.

![截屏2022-08-18 13.22.24](images/1.png)

> 如果你使用了 `yield` 关键字依赖, 依赖中的退出代码将在执行中间件*后*执行.
>
> 如果有任何后台任务(稍后记录), 它们将在执行中间件*后*运行.

要创建中间件你可以在函数的顶部使用装饰器 `@app.middleware("http")`.

中间件参数接收如下参数：

> - `request`.
> - 一个函数`call_next`，它将接收request，作为参数.
>   - 这个函数将 `request` 传递给相应的 *路径操作*.
>   - 然后它将返回由相应的*路径操作*生成的 `response`.
> - 然后你可以在返回 `response` 前进一步修改它.

```python
import uvicorn
from fastapi import FastAPI

from fastapi import Request
from fastapi.responses import Response
import time

app = FastAPI()


@app.middleware("http")
async def m2(request: Request, call_next):
    # 请求代码块
    print("m2 request")
    response = await call_next(request)
    # 响应代码块
    response.headers["author"] = "moluo"
    print("m2 response")
    return response


@app.middleware("http")
async def m1(request: Request, call_next):
    # 请求代码块
    print("m1 request")
    # if request.client.host in ["127.0.0.1", ]:  # 黑名单
    #     return Response(content="visit forbidden")

    # if request.url.path in ["/user"]:
    #     return Response(content="visit forbidden")

    start = time.time()

    response = await call_next(request)
    # 响应代码块
    print("m1 response")
    end = time.time()
    response.headers["ProcessTimer"] = str(end - start)
    return response


@app.get("/user")
def get_user():
    time.sleep(3)
    print("get_user函数执行")
    return {
        "user": "current user"
    }


@app.get("/item/{item_id}")
def get_item(item_id: int):
    time.sleep(2)
    print("get_item函数执行")
    return {
        "item_id": item_id
    }


if __name__ == '__main__':
    uvicorn.run('main:app', host='127.0.0.1', port=8030, reload=True,
                debug=True, workers=1)

```

#### 4.2、CORS

 ```html
 <!DOCTYPE html>
 <html lang="en">
 <head>
     <meta charset="UTF-8">
     <title>Title</title>
     <script src="https://cdn.bootcdn.net/ajax/libs/jquery/3.6.0/jquery.js"></script>
 </head>
 <body>
 
 <p>click</p>
 
 <script>
   
     $("p").click(function () {
         $.ajax({
             url: "http://127.0.0.1:8080/",
             success: function (res) {
                 $("p").html(res.message)
             },
         })
     })
 
 </script>
 </body>
 </html>
 ```



```python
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
```

![image-20250808091826821](images/image-20250808091826821.png)

![image-20250808092132075](images/image-20250808092132075.png)

用fastapi+pymysql实现以上功能的添加

~~~
1.新建一个vue页面
2.创建fastapi应用,新建main.py配制跨域
3.创建一张员工表，添加以上字段
4. 添加一个接口，获取前端数据，实现本地文件上传，把文件写到static目录下。把信息写入员工表
5.获取员工信息分页展示(依赖注入)
~~~

