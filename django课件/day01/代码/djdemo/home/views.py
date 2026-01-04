from django.shortcuts import render
from django.http.response import HttpResponse


def index(request):
    # print(request.GET) # 获取当前请求的查询字符串
    # """
    # <QueryDict: {'name': ['xiaoming'], 'pwd': ['123']}>
    # """
    # print(request.GET.get("name"))
    # print(request.GET.get("pwd"))
    # print(request.GET.get("mobile"))
    # # print(request.GET["mobile"])  #

    # 获取单个查询参数
    # print(request.GET.get("name"))
    # print(request.GET.get("mobile"))
    # print(request.GET.get("lve"))

    # 获取多个查询参数，结果是一个列表
    # print(request.GET.getlist("name"))  # ['xiaoming']
    # print(request.GET.getlist("lve"))   # ['swimming', 'shopping', 'game']

    # 当客户端没有传递参数时，可以使用get或者getlist的第二个参数default设置默认值
    print(request.GET.get("size", 0))

    return HttpResponse("ok，用户中心")


def index2(request):
    """request.POST"""
    # 获取请求体数据，注意：request.POST只能获取POST的请求体，不能获取PUT/PATCH的请求体
    # print(request.POST)
    # # 获取单个属性值
    # print(request.POST.get("name"))
    # print(request.POST.get("age"))

    # # 获取多个属性值
    # print(request.POST.getlist("lve")) # ['say', 'swimming']
    # print(request.GET)

    """request.body 获取请求体数据，"""
    print(request.body)  # b'{\r\n    "name":"xiaoming", \r\n    "age": 17\r\n}'

    # 接受客户端发送的json格式
    import json
    data = json.loads(request.body)
    print(data)

    return HttpResponse("ok，用户中心")


def index3(request):
    """获取包括系统环境，客户端环境和http请求的请求头等元信息"""
    # print(request.META) # 获取原生请求头
    # print(request.method)  # 获取客户端的请求方法

    """获取http请求中的请求头"""
    print(request.headers)
    """
    {
        'Content-Length': '44', 
        'Content-Type': 'application/json', 
        'User-Agent': 'PostmanRuntime/7.29.2', 
        'Accept': '*/*', 
        'Cache-Control': 'no-cache', 
        'Postman-Token': 'e538d95c-0c6c-4219-b8e5-236fdc3f152b', 
        'Host': '127.0.0.1:8000', 
        'Accept-Encoding': 'gzip, deflate, br', 
        'Connection': 'keep-alive'
    }
    """

    """获取自定义的http请求头"""
    print(request.META.get("HTTP_COMPANY"))
    print(request.headers.get("company"))  # 强烈建议使用这个
    return HttpResponse("ok，用户中心")


def index4(request):
    """获取客户端上传的文件，可以接收一个文件，也可以多个文件同时接收"""
    # print(request.FILES)  # request.FILES只能接受POST请求上传的文件，其他请求无法获取
    """
    <MultiValueDict: {'avatar': [<InMemoryUploadedFile: demo.py (application/octet-stream)>]}>
    """
    # file = request.FILES.get("avatar")
    # print(file, type(file))

    # 一次性处理多个上传文件
    import os
    # __file__ 魔术变量，写在哪里，就代表哪个文件
    print(os.path.dirname(__file__))
    # for file in request.FILES.getlist("avatar"):
    #     with open(f"{os.path.dirname(__file__)}/{file.name}", "wb") as f:
    #         f.write(file.read())

    for file in request.FILES.getlist("avatar"):
        with open(f"./{file.name}", "wb") as f:
            f.write(file.read())

    return HttpResponse("ok，用户中心1")


from django.http.response import HttpResponse

def index5(request):
    """响应：html数据"""
    return HttpResponse(content="<h1>html代码</h1>", content_type="text/html", status=200, headers={"token": 123})


import json
def index6(request):
    """响应：json数据"""
    # data = {
    #     "id": 1,
    #     "title": "《浪潮之巅》",
    #     "content": "程序员必看书籍之一",
    #     "price": 9.9
    # }
    # json_data = json.dumps(data)

    data = [
        {"id": 1, "name": "小明"},
        {"id": 2, "name": "小辉"},
    ]
    json_data = json.dumps(data)
    return HttpResponse(content=json_data, content_type="text/json")


from django.http.response import JsonResponse
def index7(request):
    """直接返回json数据"""
    # 字典格式
    # data = {
    #     "id": 1,
    #     "title": "《浪潮之巅》",
    #     "content": "程序员必看书籍之一",
    #     "price": 9.9
    # }

    # 列表格式
    data = [
        {"id": 1, "name": "小明"},
        {"id": 2, "name": "小辉"},
    ]

    # JsonResponse 并不直接支持列表转换成json格式，需要关闭安全监测，把safe参数的值设置为False，
    return JsonResponse(data)


def index8(request):
    """返回其他数据格式的内容"""

    """返回图片"""
    # with open("./baidu.png", "rb") as f:
    #     img = f.read()
    # return HttpResponse(content=img, content_type="image/png")

    """返回压缩包"""
    with open("./djdemo.zip", "rb") as f:
        zip = f.read()
    return HttpResponse(content=zip, content_type="application/x-gzip")


def index9(request):
    """自定义响应头"""
    response = HttpResponse("ok!!!")
    response["company"] = "baidu"
    response["date"] = "2023年9月"
    return response


"""站外跳转/重定向"""
from django.http.response import HttpResponseRedirect

def index10(request):

    # response = HttpResponse(status=302)
    # response["Location"] = "https://www.163.com"
    # return response

    return HttpResponseRedirect("https://www.qq.com")


"""站内跳转"""
from django.shortcuts import redirect
from django.urls import reverse

def index11(request):
    # 除了要跳转正则路由以外，其他的路径直接写上去即可，不需要使用reverse进行解析
    url = reverse("home:index9")  # reverse("namespace:name")，namespace就是路径的前缀命名空间，name就是路径别名
    return redirect(url)