from django.views import View
from django.http.response import JsonResponse
from . import models


# Create your views here.
class StudentView(View):
    def get1(self, request):
        """获取数据"""
        """
        all() 获取全部模型对象
        """
        # student_objs = models.Student.objects.all()
        # student_list = []
        # for student in student_objs:
        #     student_list.append({
        #         "id": student.id,
        #         "name": student.name,
        #         "sex": "男" if student.sex else "女",
        #         "status": student.get_status_display(),
        #         "classmate": student.classmate,
        #         "description": student.description,
        #         "age": student.age,
        #     })

        """
        使用values直接获取数据字典组成的列表数据
        """
        # student_list = models.Student.objects.values()
        # student_list = list(student_list)
        # return JsonResponse(student_list, safe=False)

        """
        get 获取符合查询条件的一条数据，如果获取不到则抛出 DoesNotExists 异常，如果获取到符合条件的数据有多条也会抛出 MultipleObjectsReturned 异常
        """
        # student = models.Student.objects.get(name="赵华")
        # print(student, type(student))

        """
        如果获取不到则抛出 DoesNotExists 异常，
        """
        # try:
        #     student = models.Student.objects.get(name="赵晓华")
        #     result = {
        #         "code": 0,
        #         "msg": "success",
        #         "data": {
        #             "id": student.id,
        #             "name": student.name,
        #             "age": student.age
        #         }
        #     }
        # except models.Student.DoesNotExist:
        #     result = {
        #         "code": -1,
        #         "msg": "does not exists",
        #         "data": {}
        #     }
        # return JsonResponse(result)

        """
        如果获取到符合条件的数据有多条也会报错。
        """
        # try:
        #     student = models.Student.objects.get(name="吴杰")
        #     result = {
        #         "code": 0,
        #         "msg": "success",
        #         "data": {
        #             "id": student.id,
        #             "name": student.name,
        #             "age": student.age
        #         }
        #     }
        # except models.Student.MultipleObjectsReturned:
        #     result = {
        #         "code": -2,
        #         "msg": "multiple object returned!",
        #         "data": {}
        #     }
        # return JsonResponse(result)

        """
        get 在实际开发中，更多使用用于给开发者基于ID主键/唯一索引来获取一条数据
        """
        # try:
        #     # student = models.Student.objects.get(mobile="13312345615") # 唯一索引
        #     student = models.Student.objects.get(id=10) # 主键ID
        #     result = {
        #         "code": 0,
        #         "msg": "success",
        #         "data": {
        #             "id": student.id,
        #             "name": student.name,
        #             "age": student.age
        #         }
        #     }
        # except models.Student.DoesNotExist:
        #     result = {
        #         "code": -1,
        #         "msg": "does not exists",
        #         "data": {}
        #     }
        # return JsonResponse(result)

        """
        first 获取查询结果的第一条记录，如果查询数据不存在，则返回None
        """
        # student = models.Student.objects.first()
        # print(student, type(student)) # 赵华 <class 'student.models.Student'>
        # # 基于条件过滤来获取符合条件的第一条
        # student = models.Student.objects.filter(name="吴杰").first()
        # print(student, type(student)) # 吴杰 <class 'student.models.Student'>
        # # 如果查询不到，返回None
        # student = models.Student.objects.filter(name="信鸽").first()
        # print(student, type(student)) # None <class 'NoneType'>

        """
        count  统计返回查询的结果集的数量，结果是一个数字
        """
        # student_objs = models.Student.objects.all()
        # print(len(student_objs)) # 106
        student_count = models.Student.objects.count()  # 统计全表的数据量
        print(student_count) # 106

        # student_objs = models.Student.objects.filter(classmate="301").all()
        # print(len(student_objs)) # 11
        student_count = models.Student.objects.filter(classmate="301").count()
        print(student_count) # 11

        return JsonResponse({})

    def get2(self,request):
        """更新数据"""

        """使用save保存当前模型数据，并同步到数据库(更新一条数据)"""
        # student = models.Student.objects.get(id=65)
        # # 对于查询出来的模型数据，可以修改一个或多个字段，只需要在最后使用save保存即可
        # student.name = "吴小杰"
        # student.save()

        """update 更新符合条件的一条或多条数据记录（更新多条数据）"""
        # student_objs = models.Student.objects.filter(id__in=[65, 6]).all() # 先获取数据给大家观察下
        # print(student_objs)
        # 例如，把id=65和id=6的2名学生同时安排到302班里面
        models.Student.objects.filter(id__in=[65, 6]).update(classmate=302)

        return JsonResponse({})

    def get3(self, request):
        """删除数据"""

        """
        模型对象.delete()  删除一条数据
        """
        # try:
        #     student = models.Student.objects.get(id=123)
        #     student.delete()
        # except models.Student.DoesNotExist:
        #     pass

        """
        模型类.objects.delete()  # 删除全表数据！！！慎用！！！
        模型类.objects.filter(条件).delete()  # 删除符合条件的1条或多条数据
        """
        models.Student.objects.filter(id__gte=120).delete()

        return JsonResponse({})

    def get4(self, request):
        """过滤操作"""

        """
        相等运算符 exact 或者 =
        推荐使用 = 
        """
        # student1 = models.Student.objects.filter(id=3).first()
        # print(student1, type(student1)) # 陈峰 <class 'student.models.Student'>
        # student2 = models.Student.objects.filter(id__exact=3).first()
        # print(student2, type(student2)) # 陈峰 <class 'student.models.Student'>

        """
        模糊查询运算符，相当于 SQL语句中的like
        模型类.objects.filter(字段名__contains="值")  # 表示查询包含指定值的数据，等价于SQL语句：字段名 like "%值%" 
        模型类.objects.filter(字段名__startswith="值")  # 表示查询以指定值开头的数据，等价于SQL语句：字段名 like "值%" 
        模型类.objects.filter(字段名__endswith="值")  # 表示查询以指定值结尾的数据，等价于SQL语句：字段名 like "%值" 
        """
        # 例如：查找所有名字中包含"华"字的学生信息
        # student_objs = models.Student.objects.filter(name__contains="华").all()
        # print(student_objs)

        # 例如：查找所有姓李的学生出来
        # student_objs = models.Student.objects.filter(name__startswith="李").all()
        # print(student_objs)

        # 例如：查找名字以"龙"字结尾的学生信息
        student_objs = models.Student.objects.filter(name__endswith="龙").all()
        print(student_objs)

        return JsonResponse({})

    def get5(self,request):
        """空查询"""
        student_objs = models.Student.objects.filter(description__isnull=True).all()
        print(student_objs) # <QuerySet [<Student: 刘德华>]>

        return JsonResponse({})

    def get6(self,request):
        """in 值范围查询/值列表查询"""
        # 例：查询班级编号为301,302或303的学生
        # student_objs = models.Student.objects.filter(classmate__in=["301", "302", "303"]).all()
        # print(student_objs) # <QuerySet [<Student: 程星云>, <Student: 娄镇明>, <Student: 柳宗仁>, <Student: 曾嘉慧>, <Student: 王紫伊>, <Student: 黄威>, <Student: 庄信杰>, <Student: 吴杰>, <Student: 王天歌>, <Student: 王天龙>, <Student: 吴小杰>, <Student: 祝华生>, <Student: 钟无艳>, <Student: 张裕民>, <Student: 翁心颖>, <Student: 颜振超>]>

        # 练习：查询年龄是17、19、21的学生信息

        """range 数字范围查询"""
        # # 例如，查询出学号id在51~67之间的
        # student_objs = models.Student.objects.filter(id__range=(51, 67)).all()
        # print(student_objs)

        """
        比较查询
        gt 大于 (greater then)
        gte 大于等于 (greater then equal)
        lt 小于 (less then)
        lte 小于等于 (less then equal)
        """
        # # 例如：查询年龄小于18岁的学生
        # student_objs = models.Student.objects.filter(age__lt=18).all()
        # print(student_objs) # <QuerySet [<Student: 小红>, <Student: 刘德华>]>

        # 例如，查询年龄小于等于18岁的学生
        # student_objs = models.Student.objects.filter(age__lte=18).all()
        # print(student_objs) #

        # # 例如，查询年龄大于21的学生
        # student_objs = models.Student.objects.filter(age__gt=21).all()
        # print(student_objs)

        # """
        # 要实现不等于的判断，可以通过exclude来过滤
        # """
        # # 查找年龄等于17岁的所有学生
        # student_objs = models.Student.objects.filter(age=17).all()
        # print(student_objs)
        #
        # # 查找年龄不等于17岁的所有学生
        # student_objs = models.Student.objects.exclude(age=17).all()
        # print(student_objs)

        return JsonResponse({})

    def get7(self,request):
        """时间过滤"""
        # 查询添加数据时间为2020年的学生
        student_objs = models.Student.objects.filter(created_time__year="2020").all()
        print(student_objs) # <QuerySet [<Student: 刘德华>]>

        # 查询添加数据时间为11月份的学生
        student_objs = models.Student.objects.filter(created_time__month="11").all()
        print(student_objs) # <QuerySet [<Student: 刘德华>]>

        # 查询添加数据时间为2020年11月份的学生
        student_objs = models.Student.objects.filter(created_time__year="2020", created_time__month="11").all()
        print(student_objs) # <QuerySet [<Student: 刘德华>]>

        # 查询添加数据时间为2020-11-15的学生
        student_objs = models.Student.objects.filter(
            created_time__year="2020",
            created_time__month="11",
            created_time__day="5",
        ).all()
        print(student_objs)  # <QuerySet [<Student: 小红>]>

        # 查询添加数据时间为9月12号的学生
        student_objs = models.Student.objects.filter(
            created_time__month="9",
            created_time__day="12",
        ).all()
        print(student_objs)  #

        # 查询添加时间为10:00:00的学生
        student_objs = models.Student.objects.filter(
            created_time__hour="10",
        ).all()
        print(student_objs)

        # 当在模型使用datetime指定字段的数据类型以后，就不能直接通过字符串的比较来过滤查询了，因为字符串时间格式无法与datetime对象来进行很精确的判断比较
        student_objs = models.Student.objects.filter(created_time="2021-08-18 16:19:38").all()
        print(student_objs)

        # 把字符窜格式的时间转换成datetime对象，就可以查询。
        from django.utils.timezone import datetime
        # 把字符串格式时间转换成datetime时间戳对象
        timestamp = datetime.strptime("2021-08-18 16:19:38", "%Y-%m-%d %H:%M:%S")
        student_objs = models.Student.objects.filter(created_time=timestamp).all()
        print(student_objs)

        # 判断两个时间范围
        time1 = "2020-11-20 9:00:00"
        time2 = "2020-11-20 11:00:00"
        # 查询添加时间在time1与time2之间的学生信息
        student_objs = models.Student.objects.filter(
            created_time__gte=time1,
            created_time__lte=time2,
        ).all()
        print(student_objs) # <QuerySet [<Student: 刘德华>]>

        return JsonResponse({})

    def get8(self,request):
        """F对象：实现字段与字段之间的判断过滤"""
        # 查询添加数据以后没有被更新过数据的学生信息，要查询添加时间和更新时间保持一致的学生信息
        # select * from student where created_time = updated_time;
        from django.db.models import F
        student_objs = models.Student.objects.filter(created_time=F("updated_time")).all()
        for student in student_objs:
            print(student)
        return JsonResponse({})

    def get9(self,request):
        """Q对象，用于实现多个条件之间的逻辑判断，类似SQL语句中and部分或者or部分内容"""
        # 例如，要查询出301班学生或者302班的学生
        # """再此之前，我们可以使用in来查询"""
        # student_objs = models.Student.objects.filter(classmate__in=["301", "302"]).all()
        # select * from student where class in ("301", "302");
        # print(student_objs)

        """使用Q对象实现查询"""
        # from django.db.models import Q
        # student_objs = models.Student.objects.filter(Q(classmate=301) | Q(classmate=302)).all()
        # # select * from student where class = "301" or class="302"

        """使用Q对象实现更复杂的多条件 or 关系"""
        # 查询出301班的男生或者302班的男生
        # from django.db.models import Q
        # student_objs = models.Student.objects.filter(Q(classmate="301", sex=1) | Q(classmate="302", sex=1)).all()
        # # select * from student where (class="301" and sex=1) or (class="302" and sex=1)
        # print(student_objs)

        # """上面的语句可以简化"""
        # from django.db.models import Q
        # student_objs = models.Student.objects.filter(Q(classmate="301") | Q(classmate="302"), sex=1).all()
        # print(student_objs)

        """and 的实现，可以直接通过，逗号来完成"""
        # 查询 301班年龄大于20的女生
        # student_objs = models.Student.objects.filter(classmate="301", sex=False, age__gt=20).all()
        # # select * from student where class="301" and sex=0 and age > 20;
        # print(student_objs)

        # 查询301半年龄不等于20的男生
        # classmate=301
        # age != 20
        # sex = True

        # from django.db.models import Q
        # student_objs = models.Student.objects.filter(~Q(age=20), classmate="301", sex=True).all()
        # print(student_objs)

        return JsonResponse({})

    def get10(self,request):
        """结果排序 order_by()
        升序（ASC），数值从小到大，
        降序（DESC），数值从大到小，

        单字段升序  order_by("字段名"）
        单字段降序 order_by("-字段名")
        多字段排序 order_by("字段名", "字段名") # 优先级从左往右
        """
        # # 例如，查询出301班学生信息，并按年龄进行升序排序
        # student_objs = models.Student.objects.filter(classmate="301").order_by("age").values("id", "name", "age")
        # print(student_objs)
        #
        # # 例如，查询出301班学生信息，并按年龄进行降序排序
        # student_objs = models.Student.objects.filter(classmate="301").order_by("-age").values("id", "name", "age")
        # print(student_objs)

        # 例如：查询出301，302，303所有学生信息，并按班级进行升序排序，然后按年龄进行升序排序
        student_objs = models.Student.objects.filter(classmate__in=["301", "302", "303"]).order_by("age", "classmate").values("id", "name", "classmate", "age")
        print(student_objs)

        return JsonResponse({})

    def get11(self,request):
        """
        查询集 QuerySet
        在django提供的ORM操作中，当使用all()获取查询结果时，返回值就是一个Query对象
        同时，在调用filter,exclude,order_by时，如果后面没有指定查询的查询结果方法，则这3个方法的内部会自动调用all()方法，自然返回的结果也是QuerySet
        """
        # # 1. 直接使用all()的情况
        # student_objs = models.Student.objects.filter(classmate="301").all()
        # print(student_objs)
        #
        # # 2. 使用filter或exclude 但是没有指定获取结果方法，默认是all()
        # student_objs = models.Student.objects.filter(classmate="301")
        # print(student_objs)

        # # 3. 使用order_by 但是没有指定获取结果方法，默认也是all()
        # student_objs = models.Student.objects.order_by("age").all()
        # print(student_objs)

        # student_objs = models.Student.objects.order_by("age")
        # print(student_objs)

        """当使用ORM查询数据，但是并没有输出结果或没有输出模型对象的属性时，ORM是并没哟真正的操作数据库的。"""
        # student_objs = models.Student.objects.all() # 此时并没有连接数据库，执行SQL语句的。
        # for student in student_objs:
        #     pass

        """QuerySet的惰性执行，可以让重复的查询集在被多次使用时，只有首次执行一次，后面被django缓存下来，从而达到优化的目的"""
        # student_objs = models.Student.objects.all()
        # [student.id for student in student_objs]
        # [student.id for student in student_objs]

        """QuerySet提供切片与下标操作，允许我们组装SQL语句的offset与limit语句代码"""
        """下标操作"""
        # student_obj = models.Student.objects.all()[0] # 获取下标为0的1条数据，实际上就是 LIMIT 1
        # print(student_obj, type(student_obj)) # 赵华 <class 'student.models.Student'>

        # student_obj = models.Student.objects.all()[2]  # 获取下标为2的1一条数据，实际上就是  LIMIT 1 OFFSET 2
        # print(student_obj, type(student_obj))

        """切片操作"""
        # student_objs = models.Student.objects.all()[0:3] # 获取从下标0到下标3之间的数据（不包含下标3），实际上 LIMIT 3
        # print(student_objs)

        # student_objs = models.Student.objects.all()[3:6]  # 从下标3开始获取3条数据，实际上 LIMIT 3 OFFSET 3
        # print(student_objs)

        """不管使用下标还是切片，QuerySet都不会立即执行，直到调用查询结果时才真正的连接数据库执行。"""
        student_objs = models.Student.objects.all()[3:6]

        return JsonResponse({})

    def get12(self,request):
        """聚合查询"""
        """Avg 的使用"""
        # 例如，查询301班学生的平均年龄
        # from django.db.models import Avg
        # result = models.Student.objects.filter(classmate="301").aggregate(Avg("age"))
        # print(result) # {'age__avg': 21.1429}
        # print(result['age__avg'])  # 取值的格式，result["字段名__聚合函数小写"]

        """Max 与 Min的使用"""
        # # 例如，查询301班年龄最大的学生
        # from django.db.models import Max
        # result = models.Student.objects.filter(classmate="301").aggregate(Max("age"))
        # print(result["age__max"])
        # # 例如，查询301班年龄最小的学生
        # from django.db.models import Min
        # result = models.Student.objects.filter(classmate="301").aggregate(Min("age"))
        # print(result["age__min"])


        """Count 求总数"""
        # # 例如，统计301班的学生数量
        # result = models.Student.objects.filter(classmate="301").count()  # 最常用
        # print(result)
        #
        # # 上面count的内部实现，也是基于聚合函数的
        # from django.db.models import Count
        # result = models.Student.objects.filter(classmate="301").aggregate(Count("id")) # 基本不用
        # print(result["id__count"])

        """Sum 统计求和"""
        # 例如，统计301班所有学生年龄的总数
        # from django.db.models import Sum
        # result = models.Student.objects.filter(classmate="301").aggregate(Sum("age"))
        # print(result["age__sum"])

        return JsonResponse({})

    def get13(self, request):
        """
        聚合分组
        基本格式：模型类.objects.values("分组的字段名").annotate(存储结果的变量=聚合函数(字段名))
        """
        """查询每一个班级的学生平均年龄"""
        # models.Student.objects.values("classmate").annotate(存储结果的变量=聚合函数(字段名))
        from django.db.models import Avg
        results = models.Student.objects.values("classmate").annotate(avg=Avg("age"))
        print(results)

        """在分组之前使用filter过滤，filter相当于SQL语句中的WHERE"""
        # 例如，查询301，302，303，304，305，306的学生平均年龄
        from django.db.models import Avg
        result = models.Student.objects.filter(classmate__in=["301", "302", "303", "304", "305", "306"]).values("classmate").annotate(avg=Avg("age"))
        print(result)

        """在分组之后使用filter过滤，filter相当于SQL语句中的HAVING"""
        # 例如，查询301，302，303，304，305，306的学生平均年龄大于20的班级
        from django.db.models import Avg
        result = models.Student.objects.filter(classmate__in=["301", "302", "303", "304", "305", "306"]).values("classmate").annotate(avg=Avg("age")).filter(avg__gt=20)
        print(result)
        return JsonResponse({})

    def get14(self, request):
        """ORM中的原生查询"""
        sql = "select * from student"
        student_objs = models.Student.objects.raw(sql)
        for student in student_objs:
            print(student, type(student))
        return JsonResponse({})

    def get(self, request):
        """
        多库共存
        1. 先到`djdemo/settings.py`里面，在DATABASES配置项中新增一个数据库
        2. 为了方便快速演示，所以我们直接把school里面的student复制到student数据库
        use students; # 切换数据
        create table student (
                id  bigint auto_increment primary key,
                created_time datetime(6) null,
                updated_time datetime(6) null,
                name         varchar(15) not null,
                age          smallint    not null,
                sex          tinyint(1)  not null,
                class        varchar(50) not null,
                mobile       varchar(20) not null,
                description  longtext    null,
                status       int         null,
                constraint mobile unique (mobile)
            );
            # 使用以下语句复制student表的所有数据
            insert into `students`.`student` (id, created_time, updated_time, name, age, sex, class, mobile, description, status)
            select id, created_time, updated_time, name, age, sex, class, mobile, description, status from `school`.`student`;
        """
        """多库共存下，基于django底层安装的pymysql来使用原生SQL语句操作的切换数据连接，完成数据库查询的过程"""
        # from django.db import connections
        # with connections["djdemo"].cursor() as cursor:
        #     # 让游标执行SQL语句
        #     cursor.execute("select * from student")
        #     # 通过游标获取查询结果
        #     result = cursor.fetchall()
        #     print(result)

        """多库共存下，基于django的ORM模型操作，来切换数据连接完成数据库操作的过程"""
        student_objs = models.Student.objects.using("default").values("name", "age")
        print(student_objs)
        return JsonResponse({})
