## **文件上传处理**

-   当Django在处理文件上传的时候，文件数据被保存在request.FILES
-   FILES中的每个键为`<input type="file" name="字段名" />`中的name
-   注意：FILES只有在请求的方法为POST 且提交的`<form>`带有enctype="multipart/form-data" 的情况下才会包含文件。否则requests.FILES 将为一个空的类似于字典的对象
-   使用模型处理上传文件：将属性定义成models.ImageField或者models.FileField类型

```python
from django.db import models


# Create your models here.
class Software(models.Model):
    name = models.CharField(max_length=150, verbose_name="软件名称")
    version = models.CharField(max_length=50, verbose_name="版本号")
    website = models.URLField(max_length=500, verbose_name="官方网址")
    # upload_to 用于设置保存上传文件的存储子路径，跟着settings.py中存储上传文件配置项MEDIA_ROOT的后部分路径
    # ImageField是FileField的子类，FileField内部实现了基于日期时间格式生成目录的功能，所以支持使用%日期符号来自动创建目录的。
    # 而且，当同一目录下文件同名了，FileField会自动把后面重复的文件名追加补充随机字符串防止重名。
    picture = models.ImageField(upload_to="%Y/%m/%d", verbose_name="缩略图")
    downloads = models.FileField(max_length=500, upload_to="attr/%Y/%m/%d/", verbose_name="下载地址")
    created_time = models.DateTimeField(auto_now_add=True)
    updated_time = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "tb_software"
        verbose_name = "应用管理管理"
        verbose_name_plural = verbose_name

    def __str__(self):
        return f"{self.name}.{self.version}"

```

-   注意：如果属性的字段类型为图片类型ImageField，需要在python安装PIL包

```python
pip install Pillow

# 把上面User模型进行数据迁移
python manage.py makemigrations
python manage.py migrate
```

图片等文件进行上传处理时，还要在django的配置文件中设置存储文件的根路径才可以

-   在项目根目录下创建保存上传文件的根文件夹，例如：uploads
-   图片上传后，会被保存到上面创建的上传文件存储根文件夹下
-   在settings.py配置文件中，通过MEDIA_ROOT配置项来设置这个根文件夹，让django的上传文件处理类能识别到

```python
# 设置保存上传文件的公共路径
import os
MEDIA_ROOT = os.path.join(BASE_DIR, 'uploads/')
MEDIA_URL = '/uploads/'
```

使用postman，完成文件上传，或者使用模板引擎或前端代码，实现一个上传文件的表单

```html
<!doctype html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Document</title>
</head>
<body>
    <form method="post" action="http://127.0.0.1:8000/component/soft/" enctype="multipart/form-data">
        {% csrf_token %}
        软件名：<input type="text" name="name"><br><br>
        版本号：<input type="text" name="version"><br><br>
        官方网址：<input type="text" name="website"><br><br>
        版本号：<input type="text" name="version"><br><br>
        软件缩略图：<input type="file" name="picture"/><br><br>
        软件上传：<input type="file" name="downloads"/><br><br>
        <input type="submit" value="提交">
    </form>

</body>
</html>
```



视图处理上传文件的代码，`views.py`：

```python
import os

from django.views import View
from django.http.response import JsonResponse
from . import models

# Create your views here.
class SoftWareView(View):
    def post(self, request):
        """添加数据"""
        # 接受来自客户端的请求数据
        name = request.POST.get("name")
        version = request.POST.get("version")
        website = request.POST.get("website")
        picture = request.FILES.get("picture")
        downloads = request.FILES.get("downloads")
        software = models.Software.objects.create(
            name=name,
            version=version,
            website=website,
            picture=picture,
            downloads=downloads
        )

        return JsonResponse({
            "id": software.id,
            "name": software.name,
            "version": software.version,
            "website": software.website,
            # 模型字段是图片或者文件的，当前属性是文件对象，是无法直接被json序列化的，所以调用url属性才能获取url访问路径
            "picture": f"//{request.META.get('HTTP_HOST')}{software.picture.url}",
            "downloads": f"//{request.headers.get('host')}{software.downloads.url}",
        })

    def delete(self, request):
        """删除操作"""
        id = request.GET.get("id")
        software = models.Software.objects.filter(pk=id).first()
        # 通过path可以获取当前上传的绝对路径，通过绝对路径可以删除文件
        print(software.picture.path)
        # 删除操作代码：
        os.remove(software.picture.path)
        os.remove(software.downloads.path)
        return JsonResponse({})

```

~~~
from django.contrib import admin
from django.urls import path,include
from django.conf.urls.static import static
from meiduo import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('users/',include('users.urls')),
    path('goods/',include('goods.urls')),
    path('sadmin/',include('sadmin.urls')),
]+static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
~~~

urls.py，代码：

```python
from django.urls import path
from . import views


urlpatterns = [
    path("soft/", views.SoftWareView.as_view()),
]
```

效果：

![image-20230927144456251](assets/image-20230927144456251.png)





## 数据分页

分页的本质，实际上就是SQL语句的限制结果而已。

```sql
select * from tb_student 
# 能查尽查，默认查询全部数据。但是我们用户看不了也不会去看太多数据的。
# 而SQL语句有可能查询出几十万条数据，这是没必要的，所以我们可以采用limit 配合 offset来进行分页查询
select * from db_student limit 10 offset 0;  #  第1页数据，limit 0,10;
select * from db_student limit 10 offset 10;  # 第2页数据，limit 10,10;
select * from db_student limit 10 offset 20;  # 第3页数据，limit 20,10;

select * from db_student limit <size> offset <start>;  # 第n页数据，limit (n-1)*size, size;

```

Django提供了一些类实现管理数据分页，这些类位于django/core/paginator.py中。

> 注意：
>
> django提供的这些分页相关的类，默认是用于前后端不分离的。

### Paginator对象

-   Paginator(数据对象列表，int)：返回分页器对象，参数1为要进行分页的列表数据，每一页数据的条数（Limit）

#### 属性

-   count：数据对象总数，就是 len(数据对象列表) 的结果
-   num_pages：页码总数，就会 count/ Limit的结果
-   page_range：页码列表，从1开始，例如[1, 2, 3, 4]

#### 方法

-   page(num)：创建Page对象，参数num代表页码，以1开始，如果提供的页码不存在，抛出InvalidPage异常

#### 异常exception

-   InvalidPage：当向page()传入一个无效的页码时抛出
-   PageNotAnInteger：当向page()传入一个不是整数的值时抛出
-   EmptyPage：当向page()提供一个有效值，但是那个页面上没有任何对象时抛出

### Page对象

页码对象。

#### 创建对象

-   Paginator对象的page()方法返回Page对象，不需要手动构建。

#### 属性

-   object_list：当前页要显示给外界的所有数据对象的列表
-   number：当前页码，从1开始
-   paginator：当前Page对象相关的Paginator对象

#### 方法

-   has_next()：如果有下一页返回True
-   has_previous()：如果有上一页返回True
-   has_other_pages()：如果有上一页或下一页返回True
-   next_page_number()：返回下一页的页码，如果下一页不存在，抛出InvalidPage异常
-   previous_page_number()：返回上一页的页码，如果上一页不存在，抛出InvalidPage异常
-   len()：返回当前页面对象的个数
-   迭代页面对象：访问当前页面中的每个对象

### 代码示例

先设置setttings.py中的TEMPLATE模板引擎的模板目录，代码：

```python
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [ BASE_DIR / "templates" ], # 手动创建模板目录
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]
```



models.py，代码：

```python
from django.db import models


class Student(models.Model):
    STATUS = (
        (0, "正常入学"),
        (1, "正常毕业"),
        (2, "已经辍学"),
    )
    name = models.CharField(max_length=15, verbose_name="学生名字")
    age = models.SmallIntegerField(verbose_name="年龄")
    sex = models.BooleanField(default=True, verbose_name="性别")
    classmate = models.CharField(db_column="class", max_length=50, verbose_name="班级")
    mobile = models.CharField(max_length=20, unique=True, verbose_name="下载地址")
    description = models.TextField(null=True, verbose_name="个性签名")
    status = models.SmallIntegerField(null=True, verbose_name="状态码")
    created_time = models.DateTimeField(auto_now_add=True)
    updated_time = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "student"
        verbose_name = "学生信息"
        verbose_name_plural = verbose_name

    def __str__(self):
        return f"{self.name}"

```



views.py，代码：

```python
from django.shortcuts import render
from django.views import View
from django.core.paginator import Paginator
from . import models


class StudentView(View):
    def get(self, request):
        """数据分页"""
        """提供了数据对象列表以及单页数据量，创建分页器对象"""
        # Paginator(数据对象列表, limit)
        student_list = models.Student.objects.all()
        paginator = Paginator(list(student_list), 10)
        # # 数据列表的长度
        # print(paginator.count)
        # # 页码总数
        # print(paginator.num_pages)
        # # 页面列表
        # print(paginator.page_range)

        """基于分页器对象，创建分页对象"""
        # 接受客户端的页码，页面一般都是查询字符串，或者路径参数
        current_page = request.GET.get("page",1)
        page = paginator.page(current_page)
        # # 当前页要展示给外界的数据对象列表
        # print(page.object_list)
        # # 当前页码
        # print(page.number)
        # # 逆向查找当前Page分页对象的父级分页器对象
        # print(page.paginator)
        return render(request, "index.html", locals())

```

urls.py，代码：

```python
from django.urls import path
from . import views


urlpatterns = [
    path("student/", views.StudentView.as_view()),
]
```

list.html，模板代码：

```html
<!doctype html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>分页</title>
    <style>
    .table-data{
        border-collapse: collapse;
        width: 680px;
    }
    .table-data td, th{
        border: 1px solid red;
        font-weight: normal;
        text-align: center;
    }
    .paginator{
        width: 680px;
        text-align: center;
        padding-top: 10px;
    }
    .paginator a{
        color: #000;
        text-decoration: none;
        border: 1px solid lightsalmon;
        padding: 4px 8px;
        cursor: pointer;
        border-radius: 4px;
    }
    .paginator a.current,
    .paginator a:hover{
        background: lightsalmon;
        color: wheat;
    }
    </style>
</head>
<body>
    <table class="table-data">
        <tr>
            <th>ID</th>
            <th>Name</th>
            <th>Age</th>
            <th>Sex</th>
            <th>Class</th>
            <th>Mobile</th>
        </tr>
        {% for student in page.object_list %}
        <tr>
            <td>{{ student.id }}</td>
            <td>{{ student.name }}</td>
            <td>{{ student.age }}</td>
            <td>{{ student.sex }}</td>
            <td>{{ student.classmate }}</td>
            <td>{{ student.mobile }}</td>
        </tr>
        {% endfor %}
    </table>
    <div class="paginator">

        <a href="?page=1">首页</a>
        {% if page.has_previous %}
        <a href="?page={{ page.previous_page_number }}">上一页</a>
        <a href="?page={{ page.previous_page_number }}">{{ page.previous_page_number }}</a>
        {% endif %}

        <a>{{ page.number }}</a>
        {% if page.has_next %}
        <a href="?page={{ page.next_page_number }}">{{ page.next_page_number }}</a>
        <a href="?page={{ page.next_page_number }}">下一页</a>
        {% endif %}
        <a href="?page={{ page.paginator.num_pages }}">尾页</a>

    </div>
</body>
</html>
```



### ListView分页

django为了方便开发者快速的实现业务功能，针对简单视图数据的管理操作，例如增删查改操作，都有提供了封装视图类给开发者使用，在`django.views.generic`中定义了所有的封装视图类：ListView,CreateView,UpdateView,DetailView,DeleteView。

> 注意：
>
> 所有的封装视图类，都是View类的子类，所以View类中提供的http请求，也可以在封装视图类中使用，封装视图要绑定路由，一样需要使用as_view来绑定。

| 封装视图类 | 作用                           | 补充                              |
| ---------- | ------------------------------ | --------------------------------- |
| ListView   | 显示列表数据                   | 支持分页，提供get方法             |
| CreateView | 显示添加数据表单和数据添加功能 | 提供表单，提供get、post方法       |
| UpdateView | 显示更新数据表单和数据更新功能 | 提供表单，提供get、put、patch方法 |
| DetailView | 显示详情数据                   | 只显示一条数据，提供get方法       |
| DeleteView | 删除一条数据                   | 提供delete方法                    |

视图代码：

```python
from django.shortcuts import render
from django.views import View
from django.core.paginator import Paginator
from . import models


class StudentView(View):
    def get(self, request):
        """数据分页"""
        """提供了数据对象列表以及单页数据量，创建分页器对象"""
        # Paginator(数据对象列表, limit)
        student_list = models.Student.objects.all()
        paginator = Paginator(list(student_list), 10)
        # # 数据列表的长度
        # print(paginator.count)
        # # 页码总数
        # print(paginator.num_pages)
        # # 页面列表
        # print(paginator.page_range)

        """基于分页器对象，创建分页对象"""
        # 接受客户端的页码，页面一般都是查询字符串，或者路径参数
        current_page = request.GET.get("page",1)
        page = paginator.page(current_page)
        # # 当前页要展示给外界的数据对象列表
        # print(page.object_list)
        # # 当前页码
        # print(page.number)
        # # 逆向查找当前Page分页对象的父级分页器对象
        # print(page.paginator)
        return render(request, "index.html", locals())


from django.views.generic import ListView


class Student2View(ListView):
    # # 设置当前视图提供哪些方法，默认支持get
    # http_method_names = ["get"]
    # 设置当前视图类中使用模板文件名
    template_name = "index2.html"
    # 设置当前视图类中使用的模型
    model = models.Student
    # 设置分页的数据量
    paginate_by = 5
    # # 设置分页的页码，默认是"page"
    # page_kwarg = "page"
    # 在HTML模板中，代表page对象的object_list变量名
    # context_object_name = "student_list"




```

urls，代码：

```python
from django.urls import path
from . import views


urlpatterns = [
    path("student/", views.StudentView.as_view()),
    path("student2/", views.Student2View.as_view()),
]
```



index2.html，模板代码：

```html
<!doctype html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>分页</title>
    <style>
    .table-data{
        border-collapse: collapse;
        width: 680px;
    }
    .table-data td, th{
        border: 1px solid red;
        font-weight: normal;
        text-align: center;
    }
    .paginator{
        width: 680px;
        text-align: center;
        padding-top: 10px;
    }
    .paginator a{
        color: #000;
        text-decoration: none;
        border: 1px solid lightsalmon;
        padding: 4px 8px;
        cursor: pointer;
        border-radius: 4px;
    }
    .paginator a.current,
    .paginator a:hover{
        background: lightsalmon;
        color: wheat;
    }
    </style>
</head>
<body>
    <table class="table-data">
        <tr>
            <th>ID</th>
            <th>Name</th>
            <th>Age</th>
            <th>Sex</th>
            <th>Class</th>
            <th>Mobile</th>
        </tr>
        {% for student in page_obj.object_list %}
        <tr>
            <td>{{ student.id }}</td>
            <td>{{ student.name }}</td>
            <td>{{ student.age }}</td>
            <td>{{ student.sex }}</td>
            <td>{{ student.classmate }}</td>
            <td>{{ student.mobile }}</td>
        </tr>
        {% endfor %}
    </table>
    <div class="paginator">

        <a href="?page=1">首页</a>
        {% if page_obj.has_previous %}
        <a href="?page={{ page_obj.previous_page_number }}">上一页</a>
        <a href="?page={{ page_obj.previous_page_number }}">{{ page_obj.previous_page_number }}</a>
        {% endif %}

        <a>{{ page_obj.number }}</a>
        {% if page_obj.has_next %}
        <a href="?page={{ page_obj.next_page_number }}">{{ page_obj.next_page_number }}</a>
        <a href="?page={{ page_obj.next_page_number }}">下一页</a>
        {% endif %}
        <a href="?page={{ page_obj.paginator.num_pages }}">尾页</a>

    </div>
</body>
</html>
```



## **缓存 Cache**

+ 缓存就是一种优化网站性能的方案，是一个利刃，用的好可以给服务器大量降压，用得不好，反而成为压垮骆驼的最后一根草。
+ 所谓的缓存，实际上往往是把数据库中数据提取出来，并临时存放到一个第三方存储介质中，例如：内存/文件中。
+ 一般常见的缓存存储介质：内存(redis/memcached/mysql的内存表)，硬盘文件中(python，json，二进制文件，html)，CDN（内容分发网络，静态文件）

-   对于中等流量的网站来说，尽可能地减少开销是必要的。缓存数据就是为了保存那些需要很多计算资源的结果，这样的话就不必在下次重复消耗计算资源
-   Django自带了一个健壮的缓存系统来保存动态页面，避免对于每次请求都重新计算
-   Django提供了不同级别的缓存粒度：可以缓存特定视图的输出、可以仅仅缓存那些很难生产出来的部分、或者可以缓存整个网站
    -   视图缓存
    -   模板缓存
    -   缓存API
    
    注意i，这3个缓存级别不能同时使用。

### 设置缓存

-   通过设置settings.py中的CACHES配置项决定把数据缓存在哪里，是数据库中、文件系统还是在内存中
-   参数TIMEOUT：缓存的默认过期时间，以秒为单位，这个参数默认是300秒，即5分钟；设置TIMEOUT为None表示永远不会过期，值设置成0造成缓存立即失效

```python
# Cache
# https://docs.djangoproject.com/zh-hans/4.2/topics/cache/

CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.redis.RedisCache",
        "LOCATION": "redis://127.0.0.1:16379",
        "TIMEOUT": 60,
    }
}
```

-   可以将cache存到redis中，默认采用0号数据库，此处需要保证我们学习的机子上已经预装redis了。
-   在python中连接并操作redis，需要安装django-redis-cache包并配置如下：

```bash
# pip install cryptography  # 这个是连接数据库有时候涉及加密时使用的模块
pip install django-redis-cache
```

settings.py，代码：

```python
CACHES = {
    "default": {
        "BACKEND": "redis_cache.cache.RedisCache", # django-redis-cache
        "LOCATION": "redis://127.0.0.1:6379",  # 数据源格式连接写法  mysql://账号:密码@IP:端口/数据库名称?
        'TIMEOUT': 60, # 缓存失效时间，这里60秒只是为了测试而已
    },
}
```

-   可以连接redis查看存的数据

```bash
# 终端下连接redis，进行redis交互终端：
redis-cli   # memurai-cli
# 切换数据库：
select 15
select 0
# 设置一个数据，保存到指定变量名中 set 变量 值
set name xiaoming
# 查看数据的变量（键/key）：
keys *
# 获取指定变量名的数据：
get name
```



### 视图缓存

-   django.views.decorators.cache定义了cache_page装饰器，用于对视图的输出进行缓存
-   示例代码如下：

```python
"""缓存函数视图的返回结果"""
from django.http.response import HttpResponse
from django.views.decorators.cache import cache_page
import random


@cache_page(timeout=60 * 60 * 20 + random.randint(1, 9999)) # 一为了避免所有视图缓存同一时间过期，造成服务器需要在短时间内生成大量的缓存，一般是设置随机数过期时间。
def index(request):
    print("执行视图代码了！")
    return HttpResponse('hello!')


"""缓存类视图的返回结果"""
# cache_page 是基于函数视图进行缓存的，所以无法直接给类视图使用，需要使用method_decorator进行类视图转换
from django.utils.decorators import method_decorator


class IndexView(View):
    @method_decorator(cache_page(timeout=60))
    def get(self, request):
        print("执行视图代码了！")
        return HttpResponse('hello! IndexView.get')
```

-   cache_page接受一个参数：timeout，秒为单位
-   视图缓存与URL无关，如果多个URL指向同一视图，每个URL将会分别缓存

urls.py，代码：

```python
from django.urls import path
from . import views


urlpatterns = [
    path("student/", views.StudentView.as_view()),
    path("student2/", views.Student2View.as_view()),
    path("index/", views.index),
    path("index2/", views.IndexView.as_view()),
]
```

上面的视图缓存，是直接在中间件层面拦截的，当视图缓存存在时，直接在中间件就返回结果了。而开发中经常存在一个视图中提供多个数据，其中只有部分数据是缓存的，其他需要实时从数据库中读取的。这种情况就不适合使用视图缓存，而应该使用粒度更小的缓存方式-缓存API。



### **缓存API**

缓存API是针对于某个变量数据进行单独缓存的，使用上比视图缓存更为灵活。

```bash
from django.core.cache import cache
设置：cache.set(键,值,有效时间)
获取：cache.get(键)
删除：cache.delete(键)
清空：cache.clear() # 慎用，这个会把整个库所有的 缓存数据全部清空！
```

视图，代码：

```python
"""Django提供的缓存对象进行数据缓存[缓存API]"""
from django.http.response import JsonResponse
from django.core.cache import cache


class HomeView(View):
    def get(self, request):
        # 读取缓存
        student_list = cache.get("student_list")
        # 判断缓存结果，如果没有，则读取数据库并写入缓存
        if not student_list:
            print("读取数据库!")
            student_list = list(models.Student.objects.values_list())
            cache.set("student_list", student_list, 10) # 这里的10表示当前数据缓存10秒后过期，当然在实际工作中，不会设置10秒的。

        return JsonResponse(student_list, safe=False)

    def delete(self,request):
        """删除/更新数据时，记得要删除缓存哦"""
        # 删除/更新数据时，先删缓存，再删除/更新数据库的数据
        cache.delete("student_list")
        return JsonResponse({}, safe=False)

```

urls.py，代码：

```python
from django.urls import path
from . import views


urlpatterns = [
    path("student/", views.StudentView.as_view()),
    path("student2/", views.Student2View.as_view()),
    path("index/", views.index),
    path("index2/", views.IndexView.as_view()),
    path("home/", views.HomeView.as_view()),
]
```

缓存适用于哪些场景？不适用于哪些场景？

适用于数据稳定，不会经常发生变化的业务中，例如：配置信息，文章、新闻、商品等展示数据。

不适用于实时性要求比较高的业务中，例如：股市k线图，实时直播的新闻、聊天....

![image-20231102104151354](/Users/hanxiaobai/Library/Application Support/typora-user-images/image-20231102104151354.png)

![image-20231102104249917](/Users/hanxiaobai/Library/Application Support/typora-user-images/image-20231102104249917.png)

~~~
1.用paginator实现分页功能
2.实现数据的缓存

3.实现搜索加分页功能
~~~





## Admin

django内置了一个强大的叫Admin，提供给网站管理员快速开发运营后台的管理站点。

> 注意：
>
> 虽然django内置的运营站点功能齐全，但是在实际工作中如果要实现高定制性后台运营站点，很多公司都是自己另行自己从0开始搭建的或使用第三方组件对Admin进行增强美化。

相关文档： https://docs.djangoproject.com/zh-hans/4.0/ref/contrib/admin/

> 注意：
>
> 要使用Admin，必须先创建超级管理员，终端下使用如下命令创建账户。
> python manage.py createsuperuser

访问地址：http://127.0.0.1:8000/admin，访问效果如下：

~~~
python manage.py createsuperuser
~~~



![1585638280577](assets/1585638280577.png)

admin站点默认并没有提供其他的操作给我们，所以一切功能都需要我们进行配置，在项目中，我们每次创建子应用的时候都会存在一个admin.py文件，这个文件就是用于配置admin站点功能的文件。这些admin.py最终都会被项目运营的时候被django所加载并识别。

> 扩展题外话：
>
> 一般而言，我们在开发中经常以下几个术语：
> 1. **前台站点**
>    一个独立站点，这个站点和后台站点共用了一个数据库，甚至在一个目录下，大家一起运行。
>    前台站点一般是允许任何人进行注册，登录并访问。我们在网络中经常访问的网站基本都是各种网站的前台站台。
>    例如：京东、淘宝、
>
> 2. **后台站点**
>    也是一个独立站点，这个站点和前台站点共用了一个数据库，甚至在一个目录下，大家一起运行。
>    后台一般是提供公司内部不懂代码的工作人员，方便这些人更好的维护或对站点已有的数据库中的内容进行增删查改用的
>
> 在绝大部分情况下，我们所说的一个项目，往往都会涵盖了前台和后台站点，除了OA，CRM，ERP类似这种内部企业项目以外。
> 不管是前台站点或者后台站点，都是由前端代码(html,css,js)和后端代码(python,java,c++,go,php,.net,C#)所实现的。
>
> 3. **前端开发**
>    指代就是客户端开发: web前端，移动端开发，游戏客户端开发
>    web前端: 使用基于http获取服务端数据提供给客户端展示的这一类的开发。目前来说，绝大部分指代的就是js，....
>    移动端开发：js，andorid，IOS。。
>    游戏客户端：C++，js，java，。。
>
> 4. **后端开发**[服务端开发]
>    python,java,c++,go,php,.net,C#,rust

django的admin站点在没有经过任何配置的之前，就已经实现了目前业内来说比较完善的用户认证机制和权限分配系统了。

用户认证机制：基于django.contrib.auth子应用对外提供的。里面有内置的视图，模板，模型等等。

​                        已经实现了关于管理员的登录，退出，修改密码等等。

权限认证系统：基于django.contrib.auth子应用对外提供的。里面基于模型完成了基于RBAC的权限认证机制.



### RBAC权限认证机制

实现了权限认证机制以后，我们可以让不同的用户得到不同的权限，基于用户拥有的权限不同，能操作的功能或者能看到的站点内容也会产生不一样。

RBAC（Role-Base Access Control 的缩写），译作：基于角色分配的访问控制机制。

在开发中，我们一般用于项目权限的分配机制无非3种：RBAC，OAuth授权认证、RLS(Row Level Security的缩写、译作：行级数据安全)。

在网站后台运营站点这种单个站点内部，单个站点集群场景下，一般使用的都是RBAC。

在对外开发的业务站点中，基于不同的渠道，不同的领域，不同站点之间，一般都是使用OAuth2.0授权认证。

在对外开发的站点服务，如果配置多台前后台的租赁模式，多数使用RLS权限机制。



在实现过程中，因为项目业务的复杂程度不一致。所以存在有3表RBAC或5表RBAC的实现方案。

django的admin站点实际上就是基于5表RBAC的实现方案扩展出来的6表RBAC认证机制。



#### 3表RBAC认证

~~~
用户表
1  张三   1
2  小明


用户角色表
2   2
2   3


角色表
1  学生
2  项目经理
3   主任

资源表
1  综合积分


角色资源表
1  1

~~~



顾名思义，就是使用了3张表保存了权限相关的所有数据，这3张表分别是用户表（user），角色表（role/group/department），权限表（permission/auth）

![image-20210622092906059](assets/image-20210622092906059.png)

常见的场景：单个网站：小论坛，小商城，普通的后台站点。



#### 5表RBAC认证

顾名思义，就是在3表的基础上新增了**2张关系表**保存权限相关的所有数据，这5张表分别是用户表（user），角色表（role/group），权限表（permission/auth），以及新增的2张关系表：用户与角色之间的关系表（user_group）和角色与权限的关系表（group_permission）。

![image-20211025092728749](assets/image-20211025092728749.png)

常见的业务场景：大型综合论坛，大型的商城(商家入驻)，有分公司的企业内部站点，OA、ORM、ERP、权限系统。



#### Django的RBAC

是在传统的5表RBAC基础上，增加了一个关系表，用户与权限之间的关系表（user_permission）。

因为RBAC的本质是用户随着角色不同，而拥有不同的权限，而django的admin站点中，允许针对某一个用户，可以单独分配权限的。

![image-20211025092944971](assets/image-20211025092944971.png)



admin.py里面允许我们编写的代码一共可以分成2部分：



### 列表页配置

主要用于针对项目中各个子应用里面的models.py里面的模型，根据这些模型自动生成后台运营站点的管理功能。

stuapi/admin.py，代码：

```python
from django.contrib import admin
from .models import Student
# Register your models here.


class StudentModelAdmin(admin.ModelAdmin):
    """学生的模型管理器"""
    pass

# admin.site.register(模型类, 模型管理类)
admin.site.register(Student, StudentModelAdmin)
```

子应用的英文名改成中文显示，`stuapi/apps.py`，代码：

```python
from django.apps import AppConfig


class StuapiConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'stuapi'
    verbose_name = "学生管理"
    verbose_name_plural = verbose_name
```

关于列表页的配置，`stuapi/admin.py`，代码：

```python
from django.contrib import admin
from .models import Student

class StudentModelAdmin(admin.ModelAdmin):
    """列表页配置"""
    # 列表列显示的数据字段[值可以是模型的字段，也可以是模型的方法名（方法不能有参数）]
    list_display = ["id", "name", "classmate", "age", "sex", "sex_text", "born"]
    # 设置点击哪些字段可以跳转到详情页
    list_display_links = ["id"]

    # 默认排序[值只能是模型字段，不能是模型方法]
    ordering = ['-age','id']
    # 动作栏是否在上下方显示
    actions_on_top = True     # 上方控制栏是否显示,默认False表示隐藏
    actions_on_bottom = True  # 下方控制栏是否显示,默认False表示隐藏

    # 设置过滤器的字段条件[值只能是模型字段，不能是模型方法]
    list_filter = ["classmate", "sex"]  # 过滤器,按指定字段的不同值来进行展示

    # 允许直接点击列表页进入编辑的字段[值只能是模型字段，不能是模型方法]
    list_editable = ["age"]

    # 分页显示列表页数据[单页数据量]
    list_per_page = 5

    # 搜索框搜索字段条件[值只能是模型字段，不能是模型方法]
    search_fields = ["name", "classmate"]  # 搜索内容

    # 日期筛选功能[值只能是模型中的日期时间字段，不能是模型方法，也不能时其他格式字段]
    date_hierarchy = "created_time"

    """自定义方法字段"""
    def sex_text(self, obj):
        return "男" if obj.sex else "女"

    # 自定义字段列的文本描述
    sex_text.short_description = "性别"
    sex_text.admin_order_field = "sex"

    @admin.display(description="出生年份", ordering="age")
    def born(self, obj):
        from datetime import datetime
        return datetime.now().year - obj.age


admin.site.register(Student, StudentModelAdmin)
```

stuapi/models.py，代码：

```python
from django.db import models


# Create your models here.
class Student(models.Model):
    """学生信息"""
    name = models.CharField(max_length=255, verbose_name="姓名", help_text="姓名")
    sex = models.BooleanField(default=True, verbose_name="性别" ,help_text="性别")
    age = models.IntegerField(verbose_name="年龄", help_text="年龄")
    classmate = models.CharField(db_column="class", max_length=5, verbose_name="班级", help_text="班级编号为3个数字组成")
    description = models.TextField(max_length=1000, null=True, blank=True, verbose_name="个性签名", help_text="个性签名")
    created_time = models.DateTimeField(auto_now_add=True, null=True, blank=True, help_text="注册日期")

    class Meta:
        db_table = "tb_student"
        verbose_name = "学生信息"
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.name

    """自定义方法字段[如果在admin.py中设置了，就不要在这边编写了]"""
    # def sex_text(self):
    #     return "男" if self.sex else "女"
    #
    # # 自定义字段列的文本描述
    # sex_text.short_description = "性别"
    # sex_text.admin_order_field = "sex"
    #
    # def born(self):
    #     from datetime import datetime
    #     return datetime.now().year - self.age
    #
    # # 自定义字段列的文本描述
    # born.short_description = "出生年份"
    # born.admin_order_field = "age"

```

数据库和本地Django的时区有冲突，所以需要根据实际开发过程中的业务来考虑是否要修改时区关闭USE_TZ，settings.py，代码：

```python
USE_TZ = False
```



### 详情页配置

```python
from django.contrib import admin
from .models import Student

class StudentModelAdmin(admin.ModelAdmin):
    """列表页配置"""
    # 列表列显示的数据字段[值可以是模型的字段，也可以是模型的方法名（方法不能有参数）]
    list_display = ["id", "name", "classmate", "age", "sex", "sex_text", "born"]
    # 设置点击哪些字段可以跳转到详情页
    list_display_links = ["id"]

    # 默认排序[值只能是模型字段，不能是模型方法]
    ordering = ['-age','id']
    # 动作栏是否在上下方显示
    actions_on_top = True     # 上方控制栏是否显示,默认False表示隐藏
    actions_on_bottom = True  # 下方控制栏是否显示,默认False表示隐藏

    # 设置过滤器的字段条件[值只能是模型字段，不能是模型方法]
    list_filter = ["classmate", "sex"]  # 过滤器,按指定字段的不同值来进行展示

    # 允许直接点击列表页进入编辑的字段[值只能是模型字段，不能是模型方法]
    list_editable = ["age"]

    # 分页显示列表页数据[单页数据量]
    list_per_page = 5

    # 搜索框搜索字段条件[值只能是模型字段，不能是模型方法]
    search_fields = ["name", "classmate"]  # 搜索内容

    # 日期筛选功能[值只能是模型中的日期时间字段，不能是模型方法，也不能时其他格式字段]
    date_hierarchy = "created_time"

    # 自定义方法字段
    def sex_text(self, obj):
        return "男" if obj.sex else "女"

    # 自定义字段列的文本描述
    sex_text.short_description = "性别"
    sex_text.admin_order_field = "sex"

    @admin.display(description="出生年份", ordering="age")
    def born(self, obj):
        from datetime import datetime
        return datetime.now().year - obj.age


    """详情页配置"""
    # # 设置修改或添加页面的表单中显示的字段列表
    # fields = ['name', 'sex', 'age', 'classmate', "description"]

    # # 设置修改或添加页面的表单中不显示的字段列表
    # exclude = ["classmate"]

    # 字段分组展示,字段分组和上面的字段列表配置（fiedls或exclude）是互斥的。
    fieldsets = (
        ("必填项", {
            'fields': ('name', 'age', 'description')
        }),
        ('可选项', {
            'classes': ('collapse',),  # 折叠样式
            'fields': ('sex', 'classmate'),
        }),
    )

    # 添加数据的字段列配置
    add_fieldsets = (
        ("必填项", {
            'classes': ('wide',),
            'fields': ('name', 'age', 'classmate'),
        }),
        ('可选项', {
            'classes': ('collapse',),  # 折叠样式
            'fields': ('sex', 'description'),
        }),
    )


    # 识别当前操作是添加数据还是更新数据，方便加载不同的fieldsets配置
    def get_fieldsets(self, request, obj=None):
        """
        :request 本次客户端的请求处理对象
        :obj     本次客户端更新的模型对象[如果本次操作属于添加数据操作，则obj的值为None]
        """
        if obj:
            # 修改数据的操作
            return self.fieldsets
        # 添加数据的操作
        return self.add_fieldsets

    def save_model(self, request, obj, form, change):
        """
        当站点保存(添加、编辑)当前模型时自动执行的钩子方法
        区分：依靠ID来进行区分,obj是否有id
        :request 本次客户端的请求处理对象
        :obj     本次客户端操作的模型对象[如果本次操作属于添加数据操作，则obj的值为None]
        :form    本次客户端提交的表单信息
        :change  本次客户端更新数据后的表单信息
        """
        # 验证数据或者补充代码操作
        if obj.age > 100 or obj.age < 1:
            raise TypeError("年龄必须是正常人类的年龄！")

        if obj.id:
            print("更新模型操作")
        else:
            print("添加模型操作")

        return super().save_model(request, obj, form, change)  # 让当前模型继续保存数据,如果上面代码已经完成操作，这一句代码可以注释掉了。


    def delete_model(self, request, obj):
        """详情页删除操作"""
        print("详情页删除模型操作")
        return super().delete_model(request, obj)

    def delete_queryset(self, request, queryset):
        """列表页删除操作"""
        print("列表页删除模型操作")
        return super().delete_queryset(request, queryset)

admin.site.register(Student, StudentModelAdmin)
```



### SimpleUI

SimpleUI是最流行的DjangoAdmin站点的第三方模块，是一个比DjangoAdmin默认界面更漂亮更好看，使用更方便的后台站点。

构建于admin站点之上。除了simpleui以外，django2.0时代还有一个XAdmin模块，但是现在已经不再更新维护了。

文档：https://simpleui.72wo.com/

github：http://github.com/sshwsfc/django-xadmin

通过如下命令安装

```shell
pip install django-simpleui
```

在配置文件settings.py中注册如下应用

```python
INSTALLED_APPS = [
    'simpleui', # admin界面美化,必须写在admin上面
    'django.contrib.admin', # 内置的admin运营站点
    # ...
]

# 修改使用中文界面
LANGUAGE_CODE = 'zh-Hans'

# 修改时区
TIME_ZONE = 'Asia/Shanghai'
```

注册完成以后，直接访问原来的站点即可查看效果：

![image-20210622120344117](assets/image-20210622120344117.png)

simpleUI的基本配置，settings.py，代码：

```python
"""simpleUI的配置"""
SIMPLEUI_LOGIN_PARTICLES = False
SIMPLEUI_LOGO = 'https://avatars2.githubusercontent.com/u/13655483?s=60&v=4'
# SIMPLEUI_HOME_PAGE = 'https://www.163.com'
# SIMPLEUI_HOME_TITLE = '百度一下你就知道'

from django.contrib.admin import AdminSite

AdminSite.site_header = "北京xxx科技有限公司"
AdminSite.site_title = "北京xxx科技有限公司"
```



