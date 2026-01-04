import os.path

from django.http import HttpResponse
from django.shortcuts import render
from django.conf import settings

# Create your views here.
def index(request):
    """在视图中调用模板引擎提供的渲染函数实现前后端不分离"""
    # data = {"name": "杨戬", "age": 1500}
    # # return render(request, template_name="index.html", context=data)
    # return render(request, "index.html", data)

    # name = "杨戬"
    # age = 16
    # return render(request, "index.html", locals())

    name = "杨戬"
    age = 16

    # 判断是否有缓存页面，如果有缓存页面，就加载缓存页面
    from django.template.loader import get_template
    template_name = "index.html"
    if os.path.isfile(str(settings.BASE_DIR / "cache" / template_name)):
        with open(f"cache/{template_name}", "r") as f:
            content = f.read()
    else:
        print("走了数据库！")
        # 获取模板引擎对象
        template = get_template("index.html")
        # 使用模板引擎对象的渲染函数来对模板进行渲染
        content = template.render(locals(), request)
        with open(f"cache/{template_name}", "w") as f:
            f.write(str(content))
    return HttpResponse(content)


def index2(request):
    name = "杨戬"
    age = 16
    num2 = 3.14

    data1 = {1,2,3}
    data2 = (1,2,3,4)
    data3 = [1,2,3,4]

    data4 = {"name": "xiaohui", "age": 17}
    data5 = settings

    import time
    data6 = time

    book_list = [
        {"id": 10, "price": 9.90, "name": "python3天入门到挣扎", },
        {"id": 11, "price": 19.90, "name": "python7天入门到垂死挣扎", },
    ]

    return render(request, "index.html", locals())

def index3(request):
    """使用模板引擎提供的标签完成判断/循环输出"""
    name = "xiaoming"

    book_list = [
        {"id": 11, "name": "python基础入门", "price": 130.01},
        {"id": 17, "name": "Go基础入门", "price": 230.00},
        {"id": 23, "name": "PHP基础入门", "price": 330.05},
        {"id": 44, "name": "Java基础入门", "price": 730.00},
        {"id": 51, "name": "C++基础入门", "price": 300.30},
        {"id": 56, "name": "C#基础入门", "price": 100.00},
        {"id": 57, "name": "前段基础入门", "price": 380.00},
    ]

    return render(request, "index3.html", locals())