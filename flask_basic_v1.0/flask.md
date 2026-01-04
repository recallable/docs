

### **一、框架功能与核心组件**

Django、flask有什么区别

~~~
django是一个大而全的框架，为功能的而生。路由、中间件、orm、缓存、权限、认证、限流。admin后台管理、生成接口文档。drf restfull api，序列化器，三级视图。复杂度，性能低，3.0以上支持异步。本身同步框架。管理平台、电商平台。。。

flask 轻量级框架，性能而生。2.0支持异步  async  await.
io多路复用模型  select(轮询，1024) \poll（轮询，没有大小的限制）  \epoll（fd文件追踪，执行完把已经执行完的放到一个已经就绪的队列中，返回的时候只返回队列中的信息）
~~~

#### **1. Django**

- **核心组件（内置）**：

  - **路由系统**：通过 `urls.py` 配置 URL 映射，支持正则匹配和命名空间。
  - **模板引擎**：内置 Jinja2 扩展版，支持模板继承、过滤器、标签。
  - **ORM 系统**：强大的对象关系映射，支持 MySQL、PostgreSQL 等主流数据库，无需手写 SQL。
  - **Admin 后台**：自动生成管理界面，可快速配置数据增删改查。
  - **认证授权**：内置用户系统、权限管理、会话控制（支持 cookie/session）。
  - **表单处理**：`django.forms` 提供表单验证、CSRF 保护、文件上传等功能。
  - **缓存系统**：支持内存、Redis、Memcached 等多种缓存后端。
  - **安全特性**：自动防御 XSS、CSRF、SQL 注入等攻击。
  - 中间件（自带、自定义）

- **生态扩展**：官方推荐的扩展较少（因内置功能已较全），但社区有 `django-rest-framework`（API 开发）、`django-allauth`（第三方登录）等。drf序列化器、三级视图、生成接口文档

- **运行模式**：基于 **WSGI 协议**（同步模式），传统请求 - 响应循环。

- **异步支持**：3.2 版本后实验性支持异步视图，但核心组件（如 ORM）仍以同步为主，异步能力有限。

- **性能特点**：因内置功能多，框架开销较大，并发处理能力中等（需通过多进程 / 多线程扩展）。

- **底层依赖**：无特定异步库，主要基于 Python 标准库和自有代码实现。

  应用场景，后台管理系统、web项目、电商平台

#### **2. Flask**

- **定位**：轻量级 "微框架"，核心仅保留最基础功能，其余依赖扩展。

- **核心组件（内置）**：

  - **路由系统**：通过 `@app.route` 装饰器定义 URL 映射，支持动态参数。
  - **模板引擎**：集成 Jinja2（与 Django 同源，但更轻量）。
  - **请求 / 响应处理**：基础的 `request`/`response` 对象封装。
  - **会话管理**：简单的 cookie 会话支持（需扩展增强安全性）。

- **核心扩展（社区提供）**：

  - **表单处理**：`Flask-WTF` 封装 WTForms，支持验证和 CSRF 保护。
  - **数据库**：`Flask-SQLAlchemy`（ORM）、`Flask-Migrate`（数据库迁移）。
  - **命令行**：`Flask-Script`/`Flask-ClI` 支持自定义命令。
  - **认证**：`Flask-Login`（用户会话）、`Flask-JWT-Extended`（令牌认证）。
  - **API 开发**：`Flask-RESTful`/`Flask-RESTX`（构建 RESTful API）。

- 上下文处理

  应用上下文：current g

  请求上下文：request,session

- 蓝图

  模块化开发

  实现原理

  - **运行模式**：核心基于 **WSGI 协议**（同步），1.0 版本后通过 `async def` 支持异步视图，但需搭配异步 WSGI 服务器（如 `Gunicorn + Uvicorn worker`）。async  await后面跟着数据库查询，request请求
  - **异步能力**：本质仍是同步框架，异步支持为 "兼容层"，底层未完全重构为异步 I/O，性能提升有限。
  - **事件循环**：不直接依赖 `epoll` 等底层机制，而是通过 WSGI 服务器（如 `Gunicorn`）处理并发，扩展后可间接利用 `epoll`（需操作系统支持）。
  - **底层依赖**：核心代码精简，依赖 `Werkzeug`（WSGI 工具集）和 `Jinja2`（模板引擎）

  

  应用场景: 脚本的开发，mysql和es的数据同步，自动化测试，大模型开发领域接口的封装、rag构建数据获取和处理

  

#### **3. FastAPI**

- **定位**：现代化 API 框架，专注高性能接口开发，非全栈框架（不处理前端）。
- **核心组件（内置）**：
  - **路由系统**：基于装饰器，支持路径参数、查询参数、请求体等，自动解析参数类型。
  - **类型提示**：依赖 Python 类型注解，实现参数校验和类型安全。
  - **自动文档**：内置 Swagger UI（`/docs`）和 ReDoc（`/redoc`），无需额外配置。
  - **异步支持**：原生支持异步视图函数和异步 I/O 操作。
  - **依赖注入**：内置依赖注入系统，简化权限校验、数据库连接等复用逻辑。
- **生态扩展**：需搭配外部库实现额外功能，如：
  - 数据库：`SQLAlchemy`（ORM）、`Peewee`（轻量 ORM）。
  - 认证：`python-jose`（JWT）、`fastapi-security`（OAuth2）。
  - 部署：`Uvicorn`（ASGI 服务器）、`Gunicorn`（进程管理）。
  - 
- **运行模式**：基于 **ASGI 协议**（异步），原生支持异步 I/O，可充分利用 `epoll`（Linux）、`kqueue`（BSD）等高效事件循环机制。
- **异步能力**：底层基于 `Starlette`（异步 Web 框架）和 `Pydantic`（类型校验），所有 I/O 操作（如数据库、网络请求）均可异步化，并发性能优异。
- **性能特点**：异步非阻塞模型，单进程可处理大量并发连接，性能接近 Node.js 和 Go 语言的 API 框架。
- **底层依赖**：核心依赖 `Starlette`（处理 ASGI 协议）和 `Pydantic`（类型注解解析），部署需 ASGI 服务器（如 `Uvicorn`）。

### 2.简单案例

~~~python
from flask import Flask,jsonify

app=Flask(__name__)

@app.route('/')
def index():
    return jsonify({"code":200,'mes':'hello flask'})

if __name__ == '__main__':
    app.run()
~~~

### 3.请求和响应

request 就是flask中代表当前请求的 request 对象，其中一个请求上下文变量(理解成全局变量，在视图函数中直接使用可以取到当前本次请求)

常用的属性如下：

| 属性    | 说明                           | 类型           |
| :------ | :----------------------------- | :------------- |
| data    | 记录请求的数据，并转换为字符串 | *              |
| form    | 记录请求中的表单数据           | MultiDict      |
| args    | 记录请求中的查询参数           | MultiDict      |
| cookies | 记录请求中的cookie信息         | Dict           |
| headers | 记录请求中的报文头             | EnvironHeaders |
| method  | 记录请求使用的HTTP方法         | GET/POST       |
| url     | 记录请求的URL地址              | string         |
| files   | 记录请求上传的文件             | *              |

~~~python
from flask import Flask,jsonify,request

app=Flask(__name__)

@app.route('/')
def index():
    return jsonify({"code":200,'mes':'hello flask'})


@app.route('/users/',methods=['POST',"GET"])
def users():
    if request.method=='POST':
        #添加
        data = request.form
        print(data)
        return jsonify({"code":200,'mes':"data"})
    else:
        #查询
        name=request.args.get('name')
        return jsonify({"code":200,'mes':name})

if __name__ == '__main__':
    app.run(debug=True)
~~~

### 4.钩子函数

- before_first_request
  - 在处理第一个请求前执行
- before_request
  - 在每次请求前执行
  - 如果在某修饰的函数中返回了一个响应，视图函数将不再被调用
- after_request
  - 如果没有抛出错误，在每次请求后执行
  - 接受一个参数：视图函数作出的响应
  - 在此函数中可以对响应值在返回之前做最后一步修改处理
  - 需要将参数中的响应在此参数中进行返回
- teardown_request：
  - 在每次请求后执行
  - 接受一个参数：错误信息，如果有相关错误抛出

~~~python
from flask import Flask
from flask import abort

app = Flask(__name__)


# 在第一次请求之前调用，可以在此方法内部做一些初始化操作
@app.before_first_request
def before_first_request():
    print("before_first_request")


# 在每一次请求之前调用，这时候已经有请求了，可能在这个方法里面做请求的校验
# 如果请求的校验不成功，可以直接在此方法中进行响应，直接return之后那么就不会执行视图函数
@app.before_request
def before_request():
    print("before_request")
    # if 请求不符合条件:
    #     return "laowang"


# 在执行完视图函数之后会调用，并且会把视图函数所生成的响应传入,可以在此方法中对响应做最后一步统一的处理
@app.after_request
def after_request(response):
    print("after_request")
    response.headers["Content-Type"] = "application/json"
    return response


# 请每一次请求之后都会调用，会接受一个参数，参数是服务器出现的错误信息
@app.teardown_request
def teardown_request(e):
    print("teardown_request")


@app.route('/')
def index():
    return 'index'

if __name__ == '__main__':
    app.run(debug=True)
~~~

### 5.上下文处理

上下文：相当于一个容器，保存了 Flask 程序运行过程中的一些信息。

Flask中有两种上下文，请求上下文和应用上下文

## 请求上下文(request context)

思考：在视图函数中，如何取到当前请求的相关数据？比如：请求地址，请求方式，cookie等等

在 flask 中，可以直接在视图函数中使用 **request** 这个对象进行获取相关数据，而 **request** 就是请求上下文的对象，保存了当前本次请求的相关数据，请求上下文对象有：request、session

- request
  - 封装了HTTP请求的内容，针对的是http请求。举例：user = request.args.get('user')，获取的是get请求的参数。
- session
  - 用来记录请求会话中的信息，针对的是用户信息。举例：session['name'] = user.id，可以记录用户信息。还可以通过session.get('name')获取用户信息。

## 应用上下文(application context)

它的字面意思是 应用上下文，但它不是一直存在的，它只是request context 中的一个对 app 的代理(人)，所谓local proxy。它的作用主要是帮助 request 获取当前的应用，它是伴 request 而生，随 request 而灭的。

应用上下文对象有：current_app，g

### current_app

应用程序上下文,用于存储应用程序中的变量，可以通过current_app.name打印当前app的名称，也可以在current_app中存储一些变量，例如：

- 应用的启动脚本是哪个文件，启动时指定了哪些参数
- 加载了哪些配置文件，导入了哪些配置
- 连了哪个数据库
- 有哪些public的工具类、常量
- 应用跑再哪个机器上，IP多少，内存多大

```python
current_app.name
current_app.test_value='value'
```

### g变量

g 作为 flask 程序全局的一个临时变量,充当者中间媒介的作用,我们可以通过它传递一些数据，g 保存的是当前请求的全局变量，不同的请求会有不同的全局变量，通过不同的thread id区别

```python
g.name='abc'
```

> 注意：不同的请求，会有不同的全局变量

## 两者区别：

- 请求上下文：保存了客户端和服务器交互的数据
- 应用上下文：flask 应用程序运行过程中，保存的一些配置信息，比如程序名、数据库连接、应用信息等

### 6.蓝图

### 模块化

随着flask程序越来越复杂,我们需要对程序进行模块化的处理,之前学习过python的模块化管理,于是针对一个简单的flask程序进行模块化处理

~~~python
from flask import Flask,jsonify,request
from views.users import users_blue
from views.orders import orders_blue

app=Flask(__name__)
app.register_blueprint(users_blue,url_prefix='/users/')
app.register_blueprint(orders_blue,url_prefix='/orders/')

@app.route('/')
def index():
    return jsonify({"code":200,'mes':'hello flask'})


@app.before_request
def promition():
    print('每次请求前执行')

    
    

if __name__ == '__main__':
    app.run(debug=True)
    
    
    
from flask import Blueprint,request,jsonify
users_blue = Blueprint('users_blue',__name__)


@users_blue.route('/users/',methods=['POST',"GET"])
def users():
    if request.method=='POST':
        #添加
        data = request.form
        print(data)
        return jsonify({"code":200,'mes':"data"})
    else:
        #查询
        name=request.args.get('name')
        return jsonify({"code":200,'mes':name})
~~~

登录

~~~
1.登录vue页面 element ui
2.登录接口
   1.获取Post传递的数据
   2.re数据验证
   3.  'admin'   123登录成功
   4.tools封装Jwt文件 encode,decode
   5.登录调用encode生成token（半小时），retoken（一小时）返回
3.vue localStorage保存
4.vue intercaptors拦截器，在头部token
5.flask加before_request中验证
    定义白名单
    request.url获取到当前判断是否在白名单中，如果存在pass，如果不存在
    获取解析token
    是否携带token,token是否被修改，是否过期，是否退出，是否有权限操作
    
 6.退出接口
 token写入redis
 7.刷新token的接口
~~~

登录登录

~~~
1.写一个登录的vue页面
2.pymysql创建一张用户表
3.写一个登录接口，jwt登录生成token返回（tools中封装myjwt类，jwt和session的区别）
4.vue interceptors拦截器中获取到token放到头部
5.钩子函数中统一验证
    定义白名单
    判断是否在白名单中，如果存在pass
    如果不存在，获取token，解析token，判断是否过期、是否退出、多端登陆多端替换
6.退出接口，token存入redis(过期时间)
~~~



### 7.orm操作

## 常用的SQLAlchemy字段类型

| 类型名       | python中类型      | 说明                                                |
| :----------- | :---------------- | :-------------------------------------------------- |
| Integer      | int               | 普通整数，一般是32位                                |
| SmallInteger | int               | 取值范围小的整数，一般是16位                        |
| BigInteger   | int或long         | 不限制精度的整数                                    |
| Float        | float             | 浮点数                                              |
| Numeric      | decimal.Decimal   | 普通整数，一般是32位                                |
| String       | str               | 变长字符串                                          |
| Text         | str               | 变长字符串，对较长或不限长度的字符串做了优化        |
| Unicode      | unicode           | 变长Unicode字符串                                   |
| UnicodeText  | unicode           | 变长Unicode字符串，对较长或不限长度的字符串做了优化 |
| Boolean      | bool              | 布尔值                                              |
| Date         | datetime.date     | 时间                                                |
| Time         | datetime.datetime | 日期和时间                                          |
| LargeBinary  | str               | 二进制文件                                          |

## 常用的SQLAlchemy列选项

| 选项名      | 说明                                              |
| :---------- | :------------------------------------------------ |
| primary_key | 如果为True，代表表的主键                          |
| unique      | 如果为True，代表这列不允许出现重复的值            |
| index       | 如果为True，为这列创建索引，提高查询效率          |
| nullable    | 如果为True，允许有空值，如果为False，不允许有空值 |
| default     | 为这列定义默认值                                  |

## 常用的SQLAlchemy关系选项

| 选项名         | 说明                                                         |
| :------------- | :----------------------------------------------------------- |
| backref        | 在关系的另一模型中添加反向引用                               |
| primary join   | 明确指定两个模型之间使用的联结条件                           |
| uselist        | 如果为False，不使用列表，而使用标量值                        |
| order_by       | 指定关系中记录的排序方式                                     |
| secondary      | 指定多对多关系中关系表的名字                                 |
| secondary join | 在SQLAlchemy中无法自行决定时，指定多对多关系中的二级联结条件 |

2.项目搭建

![image-20250716091501892](/Users/hanxiaobai/Library/Application Support/typora-user-images/image-20250716091501892.png)

![image-20250716091557016](/Users/hanxiaobai/Library/Application Support/typora-user-images/image-20250716091557016.png)

1.新建一个项目文件夹mypro

2.在mypro下新建文件夹

~~~
学生表
1  张三   学生
2   小明

角色表
1  学生
2  老师
3   主任


资源表
1  综合积分
2  考试成绩
3  缴费

角色资源表
角色id  资源id


~~~



views

models

tools

static

test

3.新建一个config.py文件

~~~python
# 数据库配置
class Config:
    # 数据库连接 URI（以 MySQL 为例，使用 pymysql 驱动）
    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:mysql123@localhost/2504a?charset=utf8mb4"
    # 禁用 SQLAlchemy 跟踪修改（减少内存占用）
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    # 调试模式（开发环境用）
    DEBUG = True
~~~

5.在models文件夹下创建一个__init__.py

~~~python
from flask_sqlalchemy import SQLAlchemy

# 初始化 SQLAlchemy（不直接绑定 app，避免循环导入）
db = SQLAlchemy()

# 导入所有模型（确保迁移时能检测到）
from .user import *
~~~

6.在models文件夹下创建一个users.py

~~~python
from . import db  # 从 models/__init__.py 导入 db

tb_role_res = db.Table('tb_role_res',
                             db.Column('roleid', db.Integer, db.ForeignKey('role.id')),
                             db.Column('resid', db.Integer, db.ForeignKey('resource.id'))
                             )
class Resource(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(64))
    pid = db.Column(db.Integer, db.ForeignKey('resource.id'), nullable=True)
    

class Role(db.Model):
    # 定义表名
    __tablename__ = 'role'
    # 定义列对象
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(64), unique=True)
    us = db.relationship('User', backref='role')

    #repr()方法显示一个可读字符串
    def __repr__(self):
        return 'Role:%s'% self.name

class User(db.Model):
    __tablename__ = "users"  # 表名
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)  # 用户名（唯一）
    email = db.Column(db.String(100), unique=True, nullable=False)    # 邮箱（唯一）
    create_time = db.Column(db.DateTime, default=db.func.now())       # 创建时间（默认当前时间）
    role_id = db.Column(db.Integer, db.ForeignKey('role.id'))
    
    def __repr__(self):
        return f"<User {self.username}>"
~~~

4.新建一个app.py

~~~python
from flask import Flask
from flask_migrate import Migrate
from config import Config
from models import db  # 从 models/__init__.py 导入 db
from models.user import User  # 导入模型（必须导入，否则迁移无法检测）
from views.users import users_blueprint

# 初始化 Flask 应用
app = Flask(__name__)
app.config.from_object(Config)  # 加载配置

# 绑定 db 到 app
db.init_app(app)

# 初始化迁移工具（关联 app 和 db）
migrate = Migrate(app, db)

app.register_blueprint(users_blueprint)


if __name__ == "__main__":
    app.run(debug=True)
~~~

7.在views下新建一个users.py

~~~python
from flask import Blueprint
from models import db
from models.user import *

users_blueprint = Blueprint('users_blueprint',__name__)


@users_blueprint.route("/users/")
def users():
    ro1 = User(username='admin1',email='admineee@qq.com',role_id=1)
    db.session.add(ro1)
    db.session.commit()
   
    return 'ok33sss'


@users_blueprint.route("/roles/")
def roles():
    ro1 = Role(name='主任')
    db.session.add(ro1)
    db.session.commit()
   
    return 'ok33sss'
~~~

3.orm配制数据库迁移

~~~
pip install flask-sqlalchemy
pip install flask-mysqldb
~~~

数据库迁移

~~~
# 初始化迁移文件夹（仅需执行一次）
flask db init

# 生成迁移脚本，并添加注释（-m 后面是注释内容）
flask db migrate -m "初始化用户表"

# 执行迁移脚本，更新数据库
flask db upgrade


# 查看所有迁移版本
flask db history

# 回滚到上一个版本
flask db downgrade


修改模型类后
flask db migrate -m "给用户表添加age字段"
flask db upgrade
~~~

7.flask跨域配制

~~~
pip install flask-cors

from flask_cors import CORS
CORS(app)
~~~

### 8.flask orm 实现rbac权限系统

### RBAC 权限管理系统实现流程

基于角色的访问控制 (RBAC) 是企业级应用中常用的权限管理模型，下面我将为您设计一个完整的实现流程，包含 Vue+Element UI 前端和 FastAPI 后端。

#### 业务场景设计

我们设计一个企业内部管理系统的权限控制场景：

- 系统用户分为超级管理员、部门经理、普通员工三种角色
- 超级管理员拥有所有操作权限
- 部门经理可以管理本部门员工、查看部门数据
- 普通员工只能查看和编辑自己的数据
- 权限粒度控制到页面访问和按钮操作级别

#### 实现流程

1. **数据库设计**
2. **后端 API 实现 (FastAPI)**
3. **前端权限控制 (Vue+Element UI)**
4. **权限交互流程**

#### 1. 数据库设计

核心表结构:

- users (用户表)
- roles (角色表)
- permissions (权限表)
- user_roles (用户 - 角色关联表)
- role_permissions (角色 - 权限关联表)

模块的基本流程

~~~
1.分析具体的实现流程
2.接口文档
3.数据库设计（ER图、数据库字典）
4.接口开发
5.单元测试
6.部署到测试服务器
7.联调bug修复
8.测试上线
~~~

rbac权限管理实现流程

~~~
1.创建表  用户表  角色表  资源表  角色资源表
2.在用户表中添加一个用户admin，角色表中添加一个超级管理员，在资源表中添加权限管理
权限管理
   用户管理
   角色管理
   资源管理
   
 insert into resource values(0,'权限管理',0),(0,'用户管理',1),(0,'角色管理',1);
 角色资源表中初始化
 1    2
 1    3
 1    4
 
3.管理员登录，获取资源列表，vue显示资源列表

4.点击资源管理，添加资源
~~~

![image-20251215093633316](../images/image-20251215093633316.png)

![image-20251215093504373](../images/image-20251215093504373.png)

~~~
5.点击添加角色，添加角色
~~~

![image-20251215093525967](../images/image-20251215093525967.png)

角色配制资源

![image-20251215093553587](../images/image-20251215093553587.png)

acl基于用户的权限管理

~~~
资源表
id  name  pid  url

用户表
id  name  mobile  ....

用户资源表
userid  resid
~~~

rbac基于角色的权限管理 ，一共有四张表

~~~
资源表
id  name        pid    level   topid
1   销售管理      0        1       0
2   销售订单      1        2       1
3   销售订单新增   2        3       1
4   商品管理      0        1        0
5   新增          4        3       4

角色表
id  名称
1   销售
2   商品编辑
3    老师
4    学生

用户表（admin_user）
id  name   mobile       roleid
1   zs     123444...       1
2   zs1     123444...       1
3   xm     123444...        2


角色资源表
roleid  resid
1          3
2          5
~~~

rabc1角色继承

~~~
用户表

角色表
id  name       pid  types
1   基础角色1    0      1
2   基础角色2    0      1
3   讲师        1      2
4   学生        2      2

资源表
id  name  pid   url  
1
2
3

角色资源表
roleid resid
1     1
1     2
3     3
~~~

![image-20251216085953021](/Users/hanxiaobai/Library/Application Support/typora-user-images/image-20251216085953021.png)

添加用户选择角色 types=2

角色配制资源

~~~
查询角色继续的资源，从vue接收配制的资源，取差集
role = Roles.query.filter_by(id=roleid).first()
role.pid
res = RoleResource.query.filter_by(roleid=role.pid).all()
set(reslist).difference(set(res))
~~~

### rbac2资源互斥

考试系统，比赛系统

~~~

用户表

角色表
id  name      
3   讲师        
4   学生        

资源表
id  name     pid   url
1             0
2   考试管理   1
3   评分管理   1
3
4
5
6

角色资源表
4     1
4     2


互斥表
res1  res2
1      2
3      4

~~~

点击添加写入互斥表

角色配制资源

~~~
tlist = reslist+parentlist
res = 互斥表.query.filter_by(res1__in=tlist).all()
res2list=[]
for i in res:
   res2list.append(i.res2)
用tlist和res2list取交集，有说明存在互斥
~~~

二进制位运算优化  | 配制资源  &判断 ^删除

~~~

用户表

角色表
id  name      promition  
3   讲师        7
4   学生        14

资源表
id  name     pid   url      promition
1             0              
2   考试管理   1              1      1
3   评分管理   1              10     2
3                            100    4
4                                   8
5
6


~~~

添加资源的时候计算promition，菜单不用，查询promition的最大值，如果为0，promition为1，如果是其他*2

角色配制资源   资源 promiton  |操作值资源值，更新到角色表中的promition

获取角色对应的资源

~~~
role = Role.query.filter_by(id=roleid).first()
res = Res.query.filter_by(pid !=0).all()
reslist=[]
for i in reslist:
    if (i.promition  & role.promition)>0:
      reslist.append(i)
~~~

假如用户登录着，管理修改了权限，如何保持一致

~~~
menulist=['/users','/goods']   vue页面
接口before_request
token
是否有权限操作
接口权限表
1  添加用户   /users   post
2  修改用户    /users   put
3  查询用户列表  /users  get

角色接口权限表
角色id  接口id

登录接口
1.通过角色id查询角色接口权限表  key:角色id,value:[{添加用户   /users   post},]存入redis
2.before_request中获取当前的url request.url  request.method 查询redis,没有查询mysql存在redis

mysql redis
延时双删策略，删除缓存，写入新的到mysql，删除缓存
更新
~~~

不同端登录账号共存

不同端登录账号替换

~~~
登录表
id userid  token  类型   时间
1    1     asf      1    8：01
2    1     3424234  2    8：05
~~~



### https://www.axureshop.com/ys/2329570

~~~
1.orm配制
2.创建模型类迁移
3.接口文档
  用户接口、角色接口、资源接口、角色资源配制
4.开发接口，用postman
5.vue页面，联调
6.小明登录，动态获取菜单
    token retoken userid  menulist
    [{id:10,name:用户列表,pid:1,pname:'用户管理'}]
    menulist=[{id:1,name:'用户管理',son:[{id:10},{}]}]
    
7.接口权限
~~~



实现流程

1.创建模型类

~~~python
from . import db


tb_role_res = db.Table('tb_role_res',
                             db.Column('roleid', db.Integer, db.ForeignKey('role.id')),
                             db.Column('resid', db.Integer, db.ForeignKey('resource.id'))
                             )
class Resource(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(64))
    pid = db.Column(db.Integer, db.ForeignKey('resource.id'), nullable=True)

class Role(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(64))
    res = db.relationship('Resource', secondary=tb_role_res, backref=db.backref('role', lazy='dynamic'))

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(64))
    age = db.Column(db.Integer)
    roles = db.Column(db.Integer,db.ForeignKey('role.id'))
    
~~~

2.写添加接口

一对多添加

~~~python
User(name='zs',roles=1)
db.session.add_all([stu1, stu2, stu2])
~~~

多对多添加

~~~python
roleid= request.args.get('roleid')
reslist = request.args.get('reslist')
reslist= json.loads(reslist)
role = Role.query.filter_by(id=roleid).first()
resource = Resource.query.filter(Resource.id.in_(reslist)).all()
#删除此角色下所有资源
role.res = []
#添加新的资源
role.res=resource
db.session.commit()
~~~

登录后获取我的菜单并显示

~~~
1.创建模型类，实现一对多，多对多添加
2.写一个vue登录页面，调用登录接口
3.登录接口中
   1.获取用户名密码
   2.验证验证
   3.查询用户表是否存在，如果不存在登录失败
   4.如果存在查询角色对应的资源，页面资源，接口资源（redis），菜单（父子）
4.在before_request中操作
    获取token
    验证token是否过期、是否被修改、是否退出、是否有权限操作
~~~

树状结构处理

~~~python
def convert_list(list1):
    current_dict = {}
    for i in list1:
        pid = i['pid']
        id = i['id']
        if pid not in current_dict:
            current_dict[pid] = {
                'id': pid,
                'name': i['pname'],
                'son': [{'id': id, 'name': i['name']}],
            }
        else:
            current_dict[pid]['son'].append({'id': id, 'name': i['name']})
    return list(current_dict.values())
    
# 测试代码
if __name__ == "__main__":
    list1 = [
        {"id": 2, 'name': '二级1', 'pid': 1, 'pname': '一级'},
        {"id": 3, 'name': '二级2', 'pid': 1, 'pname': '一级'},
        {"id": 4, 'name': '二类', 'pid': 5, 'pname': '一级5'}
    ]
    
    result = convert_list(list1)
    print(result)
~~~
