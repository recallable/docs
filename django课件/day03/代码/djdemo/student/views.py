import json

from django.views import View
from django.http.response import JsonResponse
# 1. 先导入对应的模型
from . import models


# Create your views here.
class StudentView(View):
    def get(self, request):
        """获取多个学生数据"""
        # # 获取指定模型对应的数据表里面所有的数据记录
        """
        模型类名.objects.all()  # 获取模型对应的数据表的模型类对象
        """
        object_list = models.Student.objects.all()
        # print(type(object_list))
        """
        QuerySet是django的ORM中提供給我們使用的查询集对象【伪列表】，支持使用索引来限制查询结果的数量，但是不支持使用负数索引
        <class 'django.db.models.query.QuerySet'>
        """
        # 要获取单个模型对象
        # print(object_list[0], type(object_list[0])) # 赵华 <class 'student.models.Student'>
        # student = object_list[0]
        # # 获取模型对象的字段属性
        # print(student.id, student.pk)  # 获取主键
        # print(student.name, student.description) # 获取其他属性
        # print(student.created_time.strftime("%Y-%m-%d %H:%M:%S")) # 获取日期格式的内容
        # # 当字段声明中，使用choices可选值选项以后，在模型对象里面就可以通过get_<字段名>_display() 来获取当前选项的文本提示
        # print(student.status, student.get_status_display())


        # QuerySet里面的成员是模型对象，不能直接被json转换成数据，所以我们需要先转换对象为字典，然后经过json处理才可以给客户端
        student_list = []
        for object in object_list:
            student_list.append({
                "id": object.id,
                "name": object.name,
                "age": object.age,
                "sex": object.sex,
                "classmate": object.classmate,
                "description": object.description,
                "created_time": object.created_time,
                "updated_time": object.updated_time,
                "status": object.get_status_display(),
            })

        # # 上面的代码也可以使用推导式一句话搞定，但是不好排查错误
        # student_list = [{
        #  "id": object.id,
        #  "name": object.name,
        #  "age": object.age,
        #  "sex": object.sex,
        #  "classmate": object.classmate,
        #   "description": object.description,
        #  } for object in object_list]

        """
        all()返回的是模型对象列表，如果要获取字典列表，则可以使用values()
        values() 调用时没有传递参数，则默认获取所有字段内容

        """
        # student_list = models.Student.objects.values("id", "name")
        # student_list = models.Student.objects.values()
        return JsonResponse(list(student_list), safe=False)

    def post(self, request):

        # 1. 接收客户端发送过来的数据
        data = json.loads(request.body)
        # 2. 参数校验和格式转换

        # 3. 基于模型对象的save方法就可以完成添加的操作
        """使用save方法添加数据"""
        # student = models.Student(
        #     name=data['name'],
        #     age=data['age'],
        #     sex=data['sex'],
        #     description=data['description'],
        #     mobile=data['mobile'],
        #     classmate=data['classmate'],
        #     status=data['status'],
        # )
        # student.save()

        # """使用create方法来添加数据"""
        # student = models.Student.objects.create(
        #     name=data['name'],
        #     age=data['age'],
        #     sex=data['sex'],
        #     description=data['description'],
        #     mobile=data['mobile'],
        #     classmate=data['classmate'],
        #     status=data['status'],
        # )
        # data = {
        #     "id": student.id,
        #     "name": student.name
        # }

        # """使用bulk_create批量创建多条数据"""
        # stu1 = models.Student(name="小黄人1号", age=17, sex=True, status=0, classmate=301, mobile="13012341234", description="卜乃奈")
        # stu2 = models.Student(name="小黄人2号", age=17, sex=False, status=0, classmate=301, mobile="13012341236", description="卜乃奈")
        # stu3 = models.Student(name="小黄人3号", age=17, sex=True, status=0, classmate=301, mobile="13012341235", description="卜乃奈")
        # stu4 = models.Student(name="小黄人3号", age=17, sex=True, status=0, classmate=301, mobile="13012341238", description="卜乃奈")
        #
        # # 4. 返回结果
        # # bulk_create的执行结果是成功添加到数据库的数据集对象QuerySet
        # ret = models.Student.objects.bulk_create([stu1, stu2, stu3, stu4])
        # print(ret)
        # return JsonResponse({"successed":len(ret)}, status=201, safe=False)

    def put(self,request):
        """更新数据"""
        data = {}
        return JsonResponse(data, status=201)

    def delete(self,request):
        """删除数据"""
        data = {}
        return JsonResponse(data, status=204)
