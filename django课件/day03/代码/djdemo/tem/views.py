from django.shortcuts import render
from datetime import datetime

# Create your views here.
def index(request):
    """过滤器"""
    title = "我的标题"
    content = '我的个人主页：<a href="http://www.baidu.com">点击查看</a>'
    now = datetime.now()

    filesize = 3276822

    addresses = ["北京市", "昌平区", "上庄"]

    book_list = [
        {"id": 11, "name": "python基础入门", "price": 130.00},
        {"id": 17, "name": "Go基础入门", "price": 230.50},
        {"id": 23, "name": "PHP基础入门", "price": 330.06},
        {"id": 44, "name": "Java基础入门", "price": 730.88},
        {"id": 51, "name": "C++基础入门", "price": 300.01},
        {"id": 56, "name": "C#基础入门", "price": 100.00},
        {"id": 57, "name": "前段基础入门", "price": 380.50},
    ]

    mobile = "13312345678"

    users = {
        "sex": 1,
        "name": "小明"
    }

    return render(request, "index.html", locals())


def index2(request):
    """模板分离技术"""
    return render(request, "index2.html", locals())

def index3(request):
    """模板分离技术"""
    return render(request, "index3.html", locals())

def user(request):
    """模板继承技术"""
    return render(request, "user.html", locals())

def home(request):
    """模板继承技术"""
    return render(request, "home.html", locals())

def goods(request):
    """模板继承技术"""
    return render(request, "goods.html", locals())

def index6(request):
    """在HTML模板中显示来自django的静态文件"""
    return render(request, "index6.html", locals())
