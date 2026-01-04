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


"""同步函数视图"""
import time

# def home1(request):
#     time.sleep(5)
#     return HttpResponse('Hello, sync view!')
#
# def home2(request):
#     time.sleep(5)
#     return HttpResponse('Hello, sync view2!')

"""异步视图"""
import asyncio
async def home3(request):
    # asyncio.sleep(5)
    await asyncio.sleep(5)
    return HttpResponse('Hello, async view!')

async def home4(request):
    # asyncio.sleep(5)
    await asyncio.sleep(5)
    return HttpResponse('Hello, async view!')

async def home5(request):
    # asyncio.sleep(5)
    await asyncio.sleep(5)
    return HttpResponse('Hello, async view!')

async def home6(request):
    # asyncio.sleep(5)
    await asyncio.sleep(5)
    return HttpResponse('Hello, async view!')

async def home7(request):
    # asyncio.sleep(5)
    await asyncio.sleep(5)
    return HttpResponse('Hello, async view!')

async def home8(request):
    # asyncio.sleep(5)
    return HttpResponse('Hello, async view!')