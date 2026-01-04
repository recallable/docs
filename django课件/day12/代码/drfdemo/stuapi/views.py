import json
from django.views import View
from django.http.response import JsonResponse
from . import models


# Create your views here.
class StudentListAPIView(View):
    def get(self, request):
        """获取所有学生列表信息"""
        student_list = list(models.Student.objects.values())
        return JsonResponse(student_list, safe=False)

    def post(self, request):
        """添加一个学生信息"""
        # 接收客户端提交的数据
        data = json.loads(request.body)
        # 校验数据
        # 数据库操作
        student = models.Student.objects.create(**data)
        # 返回操作结果
        return JsonResponse({
            "id": student.id,
            "name": student.name,
            "sex": student.sex,
            "age": student.age,
            "classmate": student.classmate,
            "mobile": student.mobile,
            "status": student.status,
            "description": student.description,
        }, status=201)


class StudentInfoAPIView(View):
    def get(self, request, pk):
        """获取一个学生信息"""
        try:
            student = models.Student.objects.get(pk=pk)
        except models.Student.DoesNotExist:
            return JsonResponse({}, status=404)

        return JsonResponse({
            "id": student.id,
            "name": student.name,
            "sex": student.sex,
            "age": student.age,
            "classmate": student.classmate,
            "mobile": student.mobile,
            "status": student.status,
            "description": student.description,
        })

    def put(self, request, pk):
        """更新一个学生信息"""
        # 校验ID是否存在
        try:
            student = models.Student.objects.get(pk=pk)
        except models.Student.DoesNotExist:
            return JsonResponse({}, status=404)

        # 接收客户端数据
        data = json.loads(request.body)

        # 校验数据

        # 数据库操作
        # models.Student.objects.filter(id=student.id).update(**data)
        # student= models.Student.objects.get(pk=student.id)
        if data.get('name'):
            student.name = data.get('name')
        if data.get('sex'):
            student.sex = data.get('sex')
        if data.get('age'):
            student.age = data.get('age')
        if data.get('mobile'):
            student.mobile = data.get('mobile')
        if data.get('description'):
            student.description = data.get('description')
        if data.get('status'):
            student.status = data.get('status')
        student.save()

        # 返回操作结果
        return JsonResponse({
            "id": student.id,
            "name": student.name,
            "sex": student.sex,
            "age": student.age,
            "classmate": student.classmate,
            "mobile": student.mobile,
            "status": student.status,
            "description": student.description,
        }, status=201)

    def delete(self, request, pk):
        """删除一个学生信息"""
        models.Student.objects.filter(pk=pk).delete()
        return JsonResponse({}, status=204)
