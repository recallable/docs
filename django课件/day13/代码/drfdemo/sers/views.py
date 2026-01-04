import json
from django.views import View
from django.http.response import JsonResponse
from stuapi import models
from . import serializers


# Create your views here.
class StudentView(View):
    def get1(self, request):
        """使用序列化器之前"""
        # 模型读取数据
        student_objs = models.Student.objects.all()
        # 序列化转换数据
        student_list = []
        # for student in student_objs:
        #     student_list.append({
        #         "id": student.id,
        #         "name": student.name,
        #         "sex": student.sex,
        #         "age": student.age,
        #         "mobile": student.mobile,
        #         "description": student.description,
        #         "status": student.status,
        #     })
        # 响应数据
        return JsonResponse(student_list, safe=False)

    def get(self, request):
        """使用序列化器之后"""
        # 模型读取数据
        student_objs = models.Student.objects.all()
        # 序列化转换数据
        serializer = serializers.StudentSerializer(instance=student_objs, many=True) # many=True 表示instance参数是一个列表，序列化器内部会根据many的值判断是否需要for循环
        student_list = serializer.data  # 数据格式转换后的结果
        # 响应数据
        return JsonResponse(student_list, safe=False)


class Student1View(View):
    def get1(self, request):
        """序列化单个模型对象"""
        """使用序列化器之前"""
        # 模型读取数据
        student = models.Student.objects.first()
        # 序列化
        student_dict = {
            "id": student.id,
            "name": student.name,
            "sex": student.sex,
            "age": student.age,
            "mobile": student.mobile,
            "description": student.description,
            "status": student.status,
        }
        # 响应数据
        return JsonResponse(student_dict, safe=False)

    def get2(self,request):
        """序列化单个模型对象"""
        """使用序列化器之后"""
        # 模型读取数据
        student = models.Student.objects.first()
        # 序列化
        serializer = serializers.StudentSerializer(instance=student)  # 序列化单个模型，不需要声明many属性
        student_dict = serializer.data # 提取序列化的结果
        # 响应数据
        return JsonResponse(student_dict, safe=False)

    def get(self,request):
        """序列化多个模型"""
        # 模型读取数据
        student_objs = models.Student.objects.all()
        # 序列化转换数据
        serializer = serializers.StudentSerializer(instance=student_objs, many=True) # many=True 表示instance参数是一个列表，序列化器内部会根据many的值判断是否需要for循环
        student_list = serializer.data  # 数据格式转换后的结果
        # 响应数据
        return JsonResponse(student_list, safe=False)


class Student2View(View):
    """在添加/更新数据时，使用反序列化"""
    def post1(self, request):
        """使用序列化器之前"""
        # 接收数据
        data = json.loads(request.body)
        # 校验数据
        # 判断是否存在字段为空的情况，name，mobile，age，status，classmate
        if not data.get("name"):
            return JsonResponse({"name": "name", "errors": "姓名不能为空！"}, status=400)
        if not data.get("mobile"):
            return JsonResponse({"name": "mobile", "errors": "手机号不能为空！"}, status=400)
        if not data.get("age"):
            return JsonResponse({"name": "age", "errors": "年龄不能为空！"}, status=400)
        if data.get("status") == "":
            return JsonResponse({"name": "status", "errors": "状态不能为空！"}, status=400)
        if not data.get("classmate"):
            return JsonResponse({"name": "classmate", "errors": "班级不能为空！"}, status=400)

        # 判断age是否在合理区间
        if not (0 < data.get("age") < 100):
            return JsonResponse({"name": "age", "errors": "年龄必须真实填写！"}, status=400)

        # 验证手机号是否重复注册
        ret = models.Student.objects.filter(mobile=data.get("mobile")).first()
        if ret:
            return JsonResponse({"name": "mobile", "errors": "当前手机号已经被注册！"}, status=400)

        # 模型操作
        student = models.Student.objects.create(
            name=data.get("name"),
            mobile=data.get("mobile"),
            age=data.get("age"),
            status=data.get("status"),
            classmate=data.get("classmate"),
            description=data.get("description"),
        )

        # 序列化
        serializer = serializers.StudentSerializer(student)
        # 返回结果
        instance = serializer.data
        return JsonResponse(instance, status=201)

    def post2(self, request):
        """使用序列化器之后"""
        # 接收数据
        data = json.loads(request.body)
        # 实例化序列化器，用于反序列化必须填写data参数
        serializer = serializers.StudentSerializer(data=data)
        # # 调用序列化器的校验流程
        # if not serializer.is_valid():
        #     print(serializer.errors)  # 获取校验失败后的错误提示信息
        #     return JsonResponse(serializer.errors, status=400)
        # 除了自己接受is_valid的结果进行判断，手动返回错误信息以外，还可以由drf帮我们返回错误信息
        serializer.is_valid(raise_exception=True) # raise_exception=True 表示校验失败时，让drf自行返回错误给客户端

        # 模型操作
        student = models.Student.objects.create(
            name=data.get("name"),
            mobile=data.get("mobile"),
            age=data.get("age"),
            status=data.get("status"),
            classmate=data.get("classmate"),
            description=data.get("description"),
        )

        # 序列化
        serializer = serializers.StudentSerializer(student)
        # 返回结果
        instance = serializer.data
        return JsonResponse(instance, status=201)

    def post3(self, request):
        """添加数据操作，使用序列化器之后"""
        # 接收数据
        data = json.loads(request.body)
        # 实例化序列化器，用于反序列化必须填写data参数
        serializer = serializers.StudentSerializer(data=data)
        # 校验数据
        serializer.is_valid(raise_exception=True)
        # 模型操作
        serializer.save() # 因为上面实例化序列化器时没有传递instance参数，所以save自动调用模型类中的create方法
        # 返回结果
        instance = serializer.data
        return JsonResponse(instance, status=201)

    def put(self, request):
        """更新数据操作，使用序列化器之后"""
        # 此处为了方便演示，让客户端通过查询字符串传递id，指定要修改的模型对象
        id = request.GET.get("id")
        try:
            student = models.Student.objects.get(id=id)
        except models.Student.DoesNotExist:
            return JsonResponse({}, status=400)

        # 接收数据
        data = json.loads(request.body)
        # 实例化序列化器，用于反序列化必须填写data参数
        # serializer = serializers.StudentSerializer(instance=student, data=data) # 这种实例化序列化器的方式，在is_valid执行时，会执行全部的校验规则
        serializer = serializers.StudentSerializer(instance=student, data=data, partial=True) # 这种实例化序列化器的方式，在is_valid执行是，跳过客户端没有提交的字段的验证码
        # 校验数据
        serializer.is_valid(raise_exception=True)
        # 模型操作
        serializer.save(request=request)  # 因为上面实例化序列化器时有传递instance参数，所以save自动调用模型类中的update方法
        # 返回结果
        instance = serializer.data
        return JsonResponse(instance, status=201)


class Student3View(View):
    def get1(self,request):
        """基于模型类序列化器序列化单个模型数据"""
        # 模型读取数据
        student = models.Student.objects.first()
        # 序列化
        serializer = serializers.StudentModelSerializer(instance=student)  # 序列化单个模型，不需要声明many属性
        student_dict = serializer.data
        # 响应数据
        return JsonResponse(student_dict, safe=False)

    def get(self,request):
        """基于模型类序列化器序列化QuerySet"""
        # 模型读取数据
        student_objs = models.Student.objects.all()
        # 序列化
        serializer = serializers.StudentModelSerializer(instance=student_objs, many=True)
        student_list = serializer.data
        # 响应数据
        return JsonResponse(student_list, safe=False)

    def post(self,request):
        """基于模型类序列化器实现添加数据的校验与保存"""
        # 接收数据
        data = json.loads(request.body)
        # 实例化序列化器，用于反序列化必须填写data参数
        serializer = serializers.StudentModelSerializer(data=data)
        # 校验数据
        serializer.is_valid(raise_exception=True)
        # 模型操作
        serializer.save()  # 因为上面实例化序列化器时没有传递instance参数，所以save自动调用模型类中的create方法
        # 返回结果
        instance = serializer.data
        return JsonResponse(instance, status=201)

    def put(self,request):
        """基于模型类序列化器实现更新数据的校验与保存"""
        # 此处为了方便演示，让客户端通过查询字符串传递id，指定要修改的模型对象
        id = request.GET.get("id")
        try:
            student = models.Student.objects.get(id=id)
        except models.Student.DoesNotExist:
            return JsonResponse({"errors": "当前数据不存在！"}, status=400)

        # 接收数据
        data = json.loads(request.body)
        # 实例化序列化器
        serializer = serializers.StudentModelSerializer(instance=student, data=data)
        print(serializer)
        # 校验数据
        serializer.is_valid(raise_exception=True)
        # 模型操作
        serializer.save()  # 因为上面实例化序列化器时有传递instance参数，所以save自动调用模型类中的update方法
        # 返回结果
        instance = serializer.data
        return JsonResponse(instance, status=201)

