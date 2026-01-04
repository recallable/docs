import django.db.models.functions

from . import models
from django.views import View
from django.http.response import JsonResponse


# Create your views here.
class StudentView(View):
    """1：1模型关联"""
    def get1(self, request):
        """添加数据操作"""
        """
        唯一方式：先添加主模型数据Student, 后添加外键模型数据
        """
        # student = models.Student.objects.create(
        #     name="小白",
        #     age=17,
        #     sex=True,
        # )
        # profile = models.StudentProfile.objects.create(
        #     # student=student, # 通过指定对象的方式，可以帮我们自动绑定外键
        #     student_id=student.id,  # 等价于上一句
        #     description="一段长长长长的个性签名....",
        #     address="学生小白的家庭住址",
        #     mobile="13312345618",
        # )
        #

        """注意：不要使用以下写法，外键模型的数据无法提添加，但是不会报错。"""
        # student = models.Student.objects.create(
        #     name="小辉",
        #     age=17,
        #     sex=True,
        #     profile=models.StudentProfile(
        #         description="一段长长长长的个性签名....",
        #         address="学生小辉的家庭住址",
        #         mobile="13312345668",
        #     )
        # )

        return JsonResponse({})

    def get2(self, request):
        """查询数据"""
        """
        方式1：从主模型(主表, orm_student)查询到外键模型(附加表, orm_student_profile)
        """
        # # 例如，小明今天没上学，查询他的紧急联系电话和家庭地址
        # student = models.Student.objects.filter(name="小明").first()
        # if student:
        #     # profile就是在StudentProfile里面定义的 related_name
        #     print(student.profile.mobile)
        #     print(student.profile.address)

        """
        方式2：使用外键模型中查询数据，以主键模型作为条件
        """
        # # 例如，小白今天没上学，查询他的紧急联系电话和家庭地址
        # profile = models.StudentProfile.objects.filter(student__name="小白").first()
        # print(profile.mobile)

        """
        方式3：从外键模型(附加表, orm_student_profile)查询到主模型(主表, orm_student)
        """
        # # 例如，根据手机号，13312345618 是谁的手机号码
        # student_profile = models.StudentProfile.objects.filter(mobile="13312345618").first()
        # if student_profile:
        #     print(student_profile.student.name)

        """
        方式4：查询主模型数据，以外键模型作为条件
        """
        # 例如，根据手机号，13312345618 是谁的手机号码
        student = models.Student.objects.filter(profile__mobile="13312345618").first()
        print(student.name)

        return JsonResponse({})

    def get3(self, request):
        """更新数据"""
        """方式1：从主模型更新外键模型数据（save）"""
        # # 例如，修改小明的家庭地址
        # student = models.Student.objects.filter(name="小明").first()
        # if student:
        #     print(student)
        #     print(student.profile)
        #     print(student.profile.address)
        #     # 直接修改，并保存即可
        #     student.profile.address = "学生小明的新家庭地址"
        #     # 修改的address是StudentProfile的字段，所以使用StudentProfile的save方法
        #     student.profile.save()

        """方式2：修改外键模型数据，使用主模型作为修改条件(update)"""
        # # 例如，修改小白的家庭地址
        # models.StudentProfile.objects.filter(student__name="小白").update(address="学生小白的新家庭地址")

        """方式3：从外键模型更新主模型数据(save)"""
        # # 例如，修改手机号："13312345618" 的学生的年龄为21岁
        # student_profile = models.StudentProfile.objects.filter(mobile="13312345618").first()
        # if student_profile:
        #     print(student_profile)
        #     print(student_profile.student)
        #     print(student_profile.student.age)
        #     student_profile.student.age = 21
        #     student_profile.student.save()

        """方式4：修改主模型数据，使用外键模型作为修改条件（update）"""
        # # 例如，修改手机号："13312345118" 的学生的年龄为18岁
        # models.Student.objects.filter(profile__mobile="13312345118").update(age=18)

        return JsonResponse({})

    def get(self,request):
        """删除操作"""
        """当on_delete=models.CASCADE时，删除主模型数据，mysql会自动删除外键模型数据"""
        # 例如，删除小明的数据记录
        # models.Student.objects.filter(name="小明").delete()

        """当on_delete=models.CASCADE时，删除外键模型数据，不会影响主模型数据的"""
        # 例如，删除手机号为13312345118的学生附加资料
        models.StudentProfile.objects.filter(mobile="13312345118").delete()

        return JsonResponse({})


class ArticleView(View):
    """1:多模型关联"""
    def get1(self,request):
        """添加数据"""
        """1. 先添加主模型，根据主模型添加外键模型"""
        # author = models.Author.objects.create(
        #     name="小明",
        #     age=23,
        #     sex=True
        # )
        # article_list = [
        #     models.Article(title="文章标题1", content="文章内容1", pubdate="2023-03-15 10:30:30", author=author),
        #     models.Article(title="文章标题2", content="文章内容2", pubdate="2023-03-16 10:30:30", author_id=author.id),
        # ]
        # models.Article.objects.bulk_create(article_list)

        """如果已经有了主模型，则直接通过查询主模型提取主键ID，再添加外键模型数据即可。"""
        # # 例如，给小明记录多2片文章
        # author = models.Author.objects.filter(name="小明").first()
        # if author:
        #     article_list = [
        #         models.Article(title="文章标题3", content="文章内容3", pubdate="2023-03-15 10:30:33", author=author),
        #         models.Article(title="文章标题4", content="文章内容4", pubdate="2023-03-16 10:30:34", author_id=author.id),
        #     ]
        #     models.Article.objects.bulk_create(article_list)

        """添加主模型，再添加外键模型的另一种写法"""
        # models.Article.objects.create(
        #     title="文章标题5",
        #     content="文章内容5",
        #     pubdate="2023-10-03 12:05:00",
        #     author=models.Author.objects.create(name="小白", age=23, sex=False)
        # )

        return JsonResponse({})

    def get2(self, request):
        """查询数据"""
        """通过主模型查找外键模型"""
        # # 例如，查询小明的所有文章
        # author = models.Author.objects.filter(name="小明").first()
        # if author:
        #     print(author)
        #     # 获取外键，article_list就是Article中related_name定义，提供给Author反向查询使用的
        #     print(author.article_list.all())

        """使用主模型作为条件，直接查询外键模型的数据"""
        # # 例如，查询小白的所有文章
        # article_list = models.Article.objects.filter(author__name="小白").all()
        # print(article_list)

        """通过外键模型查询主模型"""
        # # 例如，查询文章标题为《文章标题5》的作者
        # article = models.Article.objects.filter(title="文章标题5").first()
        # if article:
        #     print(article.author, type(article.author))
        #     print(article.author.name)

        """使用外键模型作为条件，直接查询主模型的数据"""
        # 例如，查询文章标题为《文章标题3》的作者
        author = models.Author.objects.filter(article_list__title="文章标题3").first()
        print(author)
        print(author.name)
        return JsonResponse({})

    def get3(self, request):
        """更新操作"""
        """获取主模型，再改动外键模型[外键模型可以是1个或多个，如果是多个，则需要循环]"""
        # # 把小明的所有文章发布时间修改成 2023-10-15 10:00:00
        # author = models.Author.objects.filter(name="小明").first()
        # for article in author.article_list.all():
        #     article.pubdate = "2023-10-15 10:00:00"
        #     article.save()

        """以主模型作为更新条件，更新外键模型数据"""
        # # 把小白的所有文章发布时间修改成 2023-05-05 10:00:00
        # models.Article.objects.filter(author__name="小白").update(pubdate="2023-05-05 10:00:00")

        """获取到外键模型，再改动主模型"""
        # # 例如，修改文章标题《文章标题4》的作者的年龄为27岁
        # article = models.Article.objects.filter(title="文章标题4").first()
        # article.author.age = 27
        # article.author.save()


        """以外键模型作为更新条件，更新主模型数据"""
        # # 例如，修改文章标题《文章标题1》的作者的年龄为22岁
        # models.Author.objects.filter(article_list__title="文章标题1").update(age=22)


        """外键是可以在开发中更改绑定关系"""
        # # 例如，修改文章标题《文章标题3》的作者为小白
        # article = models.Article.objects.filter(title="文章标题3").first()
        # author = models.Author.objects.filter(name="小白").first()
        # article.author = author
        # article.save()

        # # 例如，修改文章标题《文章标题3》的作者为小明
        # models.Article.objects.filter(title="文章标题3").update(
        #     author=models.Author.objects.filter(name="小明").first()
        # )

        return JsonResponse({})

    def get(self,request):
        """删除数据"""

        """当前模型的关联属性为 DO_NOTHING 所以，删除主模型并不会影响外键模型数据"""
        models.Author.objects.filter(name="小白").delete()
        return JsonResponse({})


class TeacherView(View):
    """多对多关联操作"""
    def get1(self, request):
        """添加数据"""
        """先添加实体模型，然后通过外键使用add进行关联两个模型"""
        # # 1. 先添加实体模型
        # teacher = models.Teacher.objects.create(name="大明", age=32, sex=True)
        # course = models.Course.objects.create(name="python基础课")
        # # 2. 通过外键使用add绑定关系
        # teacher.course.add(course)

        # # 也可以给已有的模型绑定关系
        # teacher = models.Teacher.objects.filter(name="大明").first()
        # course1 = models.Course.objects.create(name="python框架")
        # course2 = models.Course.objects.create(name="python项目实战")
        # teacher.course.add(course1, course2)

        return JsonResponse({})

    def get2(self, request):
        """查询数据"""
        """先查其中一个模型，接着通过外键，查询另一个模型的数据"""
        # # 例如，查询大明的授课列表
        # teacher = models.Teacher.objects.filter(name="大明").first()
        # print(teacher.course.all())

        """使用其中一个模型作为条件，查询另一个模型的数据"""
        # # 例如，查询大明的授课列表
        # course_objs = models.Course.objects.filter(teacher__name="大明").all()
        # print(course_objs)

        """反过来，也是如此"""
        # 例如，python基础课的授课老师列表
        # course = models.Course.objects.filter(name="python基础课").first()
        # print(course.teacher.all())

        # teacher_list = models.Teacher.objects.filter(course__name="python基础课").all()
        # print(teacher_list)

        return JsonResponse({})

    def get(self,request):
        """更新数据"""
        # 把大明的所有授课课程的名字后面加上（大明专讲）
        # teacher = models.Teacher.objects.filter(name="大明").first()
        # if teacher:
        #     for course in teacher.course.all():
        #         course.name = course.name + "（大明专讲）"
        #         course.save()

        # # 通过update修改【目前只支持整型】
        from django.db.models import F, Value
        from django.db.models.functions import Concat
        models.Course.objects.filter(teacher__name="大白").update(name=Concat(F("name"), Value("[精讲]")))
        return JsonResponse({})

    def get4(self,request):
        """删除数据"""
        """删除模型表记录时，对应的关系也会被删除"""
        # 删除大明的信息，mysql会自动删除绑定关系
        # models.Teacher.objects.filter(name="大明").delete()

        """解绑关系"""
        teacher = models.Teacher.objects.filter(name="大白").first()
        course = models.Course.objects.filter(name="java基础课").first()
        teacher.course.remove(course) # 注意：这并非删除课程，而是解除绑定关系而已

        return JsonResponse({})


class AreaView(View):
    def get1(self,request):
        """添加数据"""
        # # 添加省份数据，因为没有上级辖区，所以不需要声明其他字段
        # area1 = models.Area.objects.create(name="河南省")
        # area2 = models.Area.objects.create(name="河北省")
        #
        # area3 = models.Area.objects.create(name="郑州市", parent=area1)
        # models.Area.objects.create(name="开封市", parent=area1)
        # models.Area.objects.create(name="石家庄", parent=area2)
        # models.Area.objects.create(name="邯郸市", parent=area2)
        #
        # models.Area.objects.create(name="二七区", parent=area3)
        # models.Area.objects.create(name="新郑区", parent=area3)
        # models.Area.objects.create(name="郑东新区", parent=area3)

        province = models.Area.objects.create(name="广东省")
        area_list = [
            models.Area(name="佛山市"),
            models.Area(name="广州市"),
            models.Area(name="珠海市"),
            models.Area(name="深圳市"),
        ]
        # bulk属性只有在一对多的时候存在，多对多是没有。bulk允许列表中出现没有保存到数据库中的模型对象，django会自动创建到数据库中
        province.son_list.add(*area_list, bulk=False)

        return JsonResponse({})

    def get(self, request):
        """查询数据"""
        # 例如，获取河南省所有的城市
        # province = models.Area.objects.filter(name="河南省").first()
        # print(province.son_list.all())

        # city_list = models.Area.objects.filter(parent__name="河南省").all()
        # print(city_list)

        # 查询二七区是哪个城市的地区？
        # area = models.Area.objects.filter(name="二七区").first()
        # print(area.parent.name)

        # area = models.Area.objects.filter(son_list__name="二七区").first()
        # print(area)

        return JsonResponse({})
