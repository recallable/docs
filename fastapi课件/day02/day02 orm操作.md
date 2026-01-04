### 1、数据库操作

#### 1.1、ORM操作

在大型的web开发中，我们肯定会用到数据库操作，那么FastAPI也支持数据库的开发，你可以用 PostgreSQL、MySQL、 SQLite Oracle 等。本文用SQLite为例。我们看下在fastapi是如何操作设计数据库的。

fastapi是一个很优秀的框架，但是缺少一个合适的orm，官方代码里面使用的是sqlalchemy，Tortoise ORM 是受 Django 启发的易于使用的异步 ORM （对象关系映射器）。

![image-20220826133201772](/Users/hanxiaobai/Downloads/python/h2408/h2408a/doc/fastapi资料/fastapi文档/assets/image-20220826133201772.png)

[Tortoise ORM文档](https://tortoise-orm.readthedocs.io/en/latest/index.html)

> Tortoise ORM 目前支持以下[数据库](https://tortoise-orm.readthedocs.io/en/latest/databases.html#databases)：
>
> - PostgreSQL >= 9.4（使用`asyncpg`）
> - SQLite（使用`aiosqlite`）
> - MySQL/MariaDB（使用`aiomysql`或使用[asyncmy](https://github.com/long2ice/asyncmy)）

#### 1.2、创建模型

以选课系统为例：

`models.py`

```python
from tortoise.models import Model
from tortoise import fields


class Clas(Model):
    name = fields.CharField(max_length=255, description='班级名称')


class Teacher(Model):
    id = fields.IntField(pk=True)
    name = fields.CharField(max_length=255, description='姓名')
    tno = fields.IntField(description='账号')
    pwd = fields.CharField(max_length=255, description='密码')


class Student(Model):
    id = fields.IntField(pk=True)
    sno = fields.IntField(description='学号')
    pwd = fields.CharField(max_length=255, description='密码')
    name = fields.CharField(max_length=255, description='姓名')
    # 一对多
    clas = fields.ForeignKeyField('models.Clas', related_name='students')
    # 多对多
    courses = fields.ManyToManyField('models.Course', related_name='students',description='学生选课表')


class Course(Model):
    id = fields.IntField(pk=True)
    name = fields.CharField(max_length=255, description='课程名')
    teacher = fields.ForeignKeyField('models.Teacher', related_name='courses', description='课程讲师')

```

#### 1.3、aerich迁移工具

`main.py`

```python
import uvicorn
from fastapi import FastAPI
from tortoise.contrib.fastapi import register_tortoise
from settings import TORTOISE_ORM


app = FastAPI()

# 该方法会在fastapi启动时触发，内部通过传递进去的app对象，监听服务启动和终止事件
# 当检测到启动事件时，会初始化Tortoise对象，如果generate_schemas为True则还会进行数据库迁移
# 当检测到终止事件时，会关闭连接
register_tortoise(
    app,
    config=TORTOISE_ORM,
    # generate_schemas=True,  # 如果数据库为空，则自动生成对应表单，生产环境不要开
    # add_exception_handlers=True,  # 生产环境不要开，会泄露调试信息
)

if __name__ == '__main__':
    uvicorn.run('main:app', host='127.0.0.1', port=8000, reload=True,
                debug=True, workers=1)

```

`settings.py`

```python
TORTOISE_ORM = {
    'connections': {
        'default': {
            # 'engine': 'tortoise.backends.asyncpg',  PostgreSQL
            'engine': 'tortoise.backends.mysql',  # MySQL or Mariadb
            'credentials': {
                'host': '127.0.0.1',
                'port': '3306',
                'user': 'root',
                'password': '123',
                'database': 'fastapi',
                'minsize': 1,
                'maxsize': 5,
                'charset': 'utf8mb4',
                "echo": True
            }
        },
    },
    'apps': {
        'models': {
            'models': ['apps.models', "aerich.models"],
            'default_connection': 'default',

        }
    },
    'use_tz': False,
    'timezone': 'Asia/Shanghai'
}
```

`aerich`是一种[ORM](https://so.csdn.net/so/search?q=ORM&spm=1001.2101.3001.7020)迁移工具，需要结合`tortoise`异步orm框架使用。安装`aerich`

```python
pip install aerich
```

#### 1. 初始化配置，只需要使用一次

```python
aerich init -t settings.TORTOISE_ORM # TORTOISE_ORM配置的位置)
```

> 初始化完会在当前目录生成一个文件：pyproject.toml和一个文件夹：migrations
>
> - `pyproject.toml`：保存配置文件路径，低版本可能是`aerich.ini`
> - `migrations`：存放迁移文件

![image-20220827153323097](/Users/hanxiaobai/Downloads/python/h2408/h2408a/doc/fastapi资料/fastapi文档/assets/image-20220827153323097.png)

#### 2. 初始化数据库，一般情况下只用一次

```python
pip3 install aiomysql
aerich init-db
```

> 1. 此时数据库中就有相应的表格
>
> 2. 如果`TORTOISE_ORM`配置文件中的`models`改了名，则执行这条命令时需要增加`--app`参数，来指定你修改的名字

![image-20220827155112380](/Users/hanxiaobai/Downloads/python/h2408/h2408a/doc/fastapi资料/fastapi文档/assets/image-20220827155112380.png)

#### 3. 更新模型并进行迁移

修改model类，重新生成迁移文件,比如添加一个字段

```python
class Admin(Model):
    ...
    xxx = fields.CharField(max_length=255)
```

````python
aerich migrate [--name] (标记修改操作) #  aerich migrate --name add_column
````

> 迁移文件名的格式为 {version_num}*{datetime}*{name|update}.json。

![image-20220827155526583](/Users/hanxiaobai/Downloads/python/h2408/h2408a/doc/fastapi资料/fastapi文档/assets/image-20220827155526583.png)

注意，此时sql并没有执行，数据库中admin表中没有xxx字段

![image-20220827160001201](/Users/hanxiaobai/Downloads/python/h2408/h2408a/doc/fastapi资料/fastapi文档/assets/image-20220827160001201.png)

#### 4. 重新执行迁移，写入数据库

```python
aerich upgrade
```

![image-20220827160341770](/Users/hanxiaobai/Downloads/python/h2408/h2408a/doc/fastapi资料/fastapi文档/assets/image-20220827160341770.png)

#### 5. 回到上一个版本

```python
aerich downgrade
```

![image-20220827160654426](/Users/hanxiaobai/Downloads/python/h2408/h2408a/doc/fastapi资料/fastapi文档/assets/image-20220827160654426.png)

#### 6. 查看历史迁移记录

```python   
aerich history
```

![image-20220827160916018](/Users/hanxiaobai/Downloads/python/h2408/h2408a/doc/fastapi资料/fastapi文档/assets/image-20220827160916018.png)

### 2、api接口与restful规范

#### api接口

应用程序编程接口（Application Programming Interface，API接口），就是应用程序对外提供了一个操作数据的入口，这个入口可以是一个函数或类方法，也可以是一个url地址或者一个网络地址。当客户端调用这个入口，应用程序则会执行对应代码操作，给客户端完成相对应的功能。

![image-20221013160754152](images/image-20221013160754152-5648475.png)

当然，api接口在工作中是比较常见的开发内容，有时候，我们会调用其他人编写的api接口，有时候，我们也需要提供api接口给其他人操作。由此就会带来一个问题，api接口往往都是一个函数、类方法、或者url或其他网络地址，不断是哪一种，当api接口编写过程中，我们都要考虑一个问题就是这个接口应该怎么编写？接口怎么写的更加容易维护和清晰，这就需要大家在调用或者编写api接口的时候要有一个明确的编写规范！！！

#### restful规范

为了在团队内部形成共识、防止个人习惯差异引起的混乱，我们都需要找到一种大家都觉得很好的接口实现规范，而且这种规范能够让后端写的接口，用途一目了然，减少客户端和服务端双方之间的合作成本。

目前市面上大部分公司开发人员使用的接口实现规范主要有：restful、RPC。

REST与技术无关，代表的是一种软件架构风格，REST是Representational State Transfer的简称，中文翻译为“表征状态转移”或“表现层状态转化”。

简单来说，REST的含义就是客户端与Web服务器之间进行交互的时候，使用HTTP协议中的4个请求方法代表不同的动作。

> GET用来获取资源
>
> POST用来新建资源 
>
> PUT用来更新资源
>
> DELETE用来删除资源。

只要API程序遵循了REST风格，那就可以称其为RESTful API。目前在前后端分离的架构中，前后端基本都是通过RESTful API来进行交互。

例如，我们现在要编写一个选课系统的接口，我们可以查询对一个学生进行查询、创建、更新和删除等操作，我们在编写程序的时候就要设计客户端浏览器与我们Web服务端交互的方式和路径。

而对于数据资源分别使用POST、DELETE、GET、UPDATE等请求动作来表达对数据的增删查改。

| GET      | /students   | 获取所有学生      |
| :------- | :---------- | :---------------- |
| 请求方法 | 请求地址    | 后端操作          |
| GET      | /students   | 获取所有学生      |
| POST     | /students   | 增加学生          |
| GET      | /students/1 | 获取编号为1的学生 |
| PUT      | /students/1 | 修改编号为1的学生 |
| DELETE   | /students/1 | 删除编号为1的学生 |

### 3、选课系统接口开发

`api/student.py`

```python
from fastapi.exceptions import HTTPException

from models import *

from pydantic import BaseModel
from typing import List, Union
from fastapi import APIRouter

api_student = APIRouter()


@api_student.get("/student")
async def getAllStudent():
    students = await Student.all().values("name", "clas__name")
    # students = await Student.filter(name__icontains='a').values("name", "clas__name")
    # print("students", students)
    # for i in students:
    #     print(i)
    #
    # rain = await Student.get(name='rain')
    # print(rain, type(rain))
    # print(rain.sno)

    return students


class StudentModel(BaseModel):
    name: str
    pwd: str
    sno: int
    clas_id: Union[int, None] = None
    courses: List[int] = []


@api_student.post("/student")
async def addStudent(stu: StudentModel):
    # 添加数据库操作
    # 方式1
    # student = Student(name=stu.name, pwd=stu.pwd, sno=stu.sno, clas_id=stu.clas)
    # await student.save()
    # 方式2
    student = await Student.create(name=stu.name, pwd=stu.pwd, sno=stu.sno, clas_id=stu.clas_id)
    print(student, dir(student))

    # 添加多对多关系记录
    courses = await Course.filter(id__in=stu.courses)
    print("courses", courses)
    await student.courses.add(*courses)
    print("student", student.courses)

    return student


@api_student.put("/student/{student_id}")
async def update_student(student_id: int, student: StudentModel):
    data = student.dict(exclude_unset=True)
    courses = data.pop("courses")
    print(data, courses)
    await Student.filter(id=student_id).update(**data)

    courses = await Course.filter(id__in=student.courses)
    edit_student = await Student.get(id=student_id)
    await edit_student.courses.clear()
    await edit_student.courses.add(*courses)

    return student


@api_student.delete("/student/{student_id}")
async def delete_student(student_id: int):
    deleted_count = await Student.filter(id=student_id).delete()  # 条件删除
    if not deleted_count:
        raise HTTPException(status_code=404, detail=f"Student {student_id} not found")
    return {}

```
