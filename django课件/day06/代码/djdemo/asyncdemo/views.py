import httpx
from django.views import View
from django.http.response import JsonResponse
from component import models
from asgiref.sync import sync_to_async


# Create your views here.
class User1View(View):
    async def __call__(self, *args, **kwargs):
        return super().__call__(*args, **kwargs)

    async def get1(self, request):
        """因为是异步视图，无法直接使用同步代码，所以报错：SynchronousOnlyOperation"""
        # student = models.Student.objects.get(id=12)
        # print(student)

        """在异步视图中，必须异步操作模型"""
        # sync_to_async(models.Student.objects.get, thread_sensitive=True)
        # 上面就是把 models.Student.objects.get 进行异步转换，在线程安全模式运行

        """异步获取一条数据"""
        # aget = sync_to_async(models.Student.objects.get, thread_sensitive=True)
        # student = await aget(id=12)  # # aget就是get的异步方法，调用方法与原来的get一样
        # return JsonResponse({"msg": "ok, get", "data": {
        #     "id": student.id,
        #     "name": student.name,
        # }})

        """异步获取多条数据"""
        # # QuerySet 惰性查询，all执行的时候，根本没发生数据操作，自然也就没有IO
        # student_objs = models.Student.objects.all()
        # student_list = []
        # async for student in student_objs:
        #     student_list.append({
        #         "id": student.id,
        #         "name": student.name,
        #     })
        # return JsonResponse({"msg": "ok, get", "data": student_list})

        """异步添加数据"""
        acreate = sync_to_async(models.Student.objects.create, thread_sensitive=False)
        student = await acreate(
            name="小柏",
            age=13,
            sex=True,
            mobile="13956567878",
            status=1,
            classmate="307",
            description="话不多数，上就完事了！")
        return JsonResponse({"msg": "ok, get", "data": {
            "id": student.id,
            "name": student.name,
        }}, status=201)


    async def get(self, request):
        """异步网络请求"""
        print("异步网络请求")
        # 同步代码在遇到IO操作时就会出现阻塞，所以异步代码在IO时需要交出程序执行权
        async with httpx.AsyncClient() as client:
            response = await client.get("https://httpbin.org/get")
        return JsonResponse(response.json())
