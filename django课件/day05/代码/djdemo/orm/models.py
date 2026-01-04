from django.db import models


# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=20, db_index=True, verbose_name="姓名")
    age = models.IntegerField(verbose_name="年龄")
    sex = models.BooleanField(null=True, blank=True, default=None, verbose_name="性别")

    class Meta:
        db_table = 'orm_student'
        verbose_name = "学生信息"
        verbose_name_plural = verbose_name

    def __str__(self):
        return str({"id": self.pk, "name": self.name, "age": self.age,  "sex": self.sex})


# 正向查询：StudentProfile -> student【外键】 -> Student.name
# 反向查询：Student.name   -> related_name -> StudentProfile -> mobile
class StudentProfile(models.Model):
    # on_delete 表示当主魔心数据被删除时，外键模型的数据怎么处理？
    # on_delete的值：
    # models.CASCADE        级联/株连，意思是，当主模型数据被删除时，外键模型数据也会被mysql自动删除
    # models.DO_NOTHING     不做任何处理，意思是，当主模型数据被删除时，外键模型不会进行任何的处理
    # models.DEFERRED       删除保护，意思是，删除主模型数据时，必须先确认外键数据已经删除了
    # models.SET_NULL       设为空，意思是，当主模型数据被删除时，外键模型中对应的外键记录值设置为Null
    # models.SET_DEFAULT    设为指定默认值，意思是，当主模型数据被删除时，外键模型中对应的外键记录值设为指定的默认值
    student = models.OneToOneField("Student", on_delete=models.CASCADE, related_name="profile")
    description = models.TextField(default="", verbose_name="个性签名")
    address = models.CharField(max_length=500, verbose_name="家庭住址")
    mobile = models.CharField(max_length=15, verbose_name="紧急联系电话")

    class Meta:
        db_table = "orm_student_profile"
        verbose_name = "学生详细信息"
        verbose_name_plural = verbose_name

    def __str__(self):
        return str({"address": self.address, "mobile": self.mobile})


class Author(models.Model):
    name = models.CharField(max_length=20, db_index=True, verbose_name="姓名")
    age = models.IntegerField(verbose_name="年龄")
    sex = models.BooleanField(null=True, blank=True, default=None, verbose_name="性别")

    class Meta:
        db_table = 'orm_author'
        verbose_name = "作者信息"
        verbose_name_plural = verbose_name

    def __str__(self):
        return str({"id": self.pk, "name": self.name, "age": self.age,  "sex": self.sex})


class Article(models.Model):
    title = models.CharField(max_length=50, verbose_name="文章标题")
    content = models.TextField(null=True, verbose_name="文章内容")
    pubdate = models.DateTimeField(null=True, verbose_name="发布时间")
    created_time = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")
    updated_time = models.DateTimeField(auto_now=True, verbose_name="创建时间")
    author = models.ForeignKey("Author", on_delete=models.SET_NULL, null=True, related_name="article_list", verbose_name="作者")

    class Meta:
        db_table = "orm_article"
        verbose_name = "文章信息"
        verbose_name_plural = verbose_name

    def __str__(self):
        return str({"id": self.id, "title": self.title, "pubdate": self.pubdate})


class Teacher(models.Model):
    name = models.CharField(max_length=20, db_index=True, verbose_name="姓名")
    age = models.IntegerField(verbose_name="年龄")
    sex = models.BooleanField(null=True, blank=True, default=None, verbose_name="性别")
    # course = models.ManyToManyField("Teacher", related_name="teacher")

    class Meta:
        db_table = 'orm_teacher'
        verbose_name = "老师信息"
        verbose_name_plural = verbose_name

    def __str__(self):
        return str({"id": self.pk, "name": self.name, "age": self.age,  "sex": self.sex})


class Course(models.Model):
    name = models.CharField(max_length=20, verbose_name="课程名称")
    teacher = models.ManyToManyField("Teacher", related_name="course")

    class Meta:
        db_table = 'orm_course'
        verbose_name = "课程信息"
        verbose_name_plural = verbose_name

    def __str__(self):
        return str({"id": self.pk, "name": self.name})


class Area(models.Model):
    """一对多的自关联"""
    name = models.CharField(max_length=50)
    parent = models.ForeignKey("self", on_delete=models.SET_NULL, related_name="son_list", null=True, blank=True)

    class Meta:
        db_table = "orm_area"
        verbose_name = '行政区划表'
        verbose_name_plural = verbose_name

    def __str__(self):
        return str({"id": self.id, "name": self.name})


class User(models.Model):
    """多对多的自关联"""
    name = models.CharField(max_length=50, unique=True, verbose_name="用户名")
    age = models.SmallIntegerField(default=0, verbose_name="年龄")
    # 因为自关联的多对多，很容易形成递归查找，所以默认情况下，django提供的多对多自关联是不支持反向查询，
    # 但是我们可以通过 symmetrical=True 设置django支持反向查询，但是会损耗性能。
    friends = models.ManyToManyField("self", symmetrical=True)

    class Meta:
        db_table = "orm_user"
        verbose_name = '用户信息表'
        verbose_name_plural = verbose_name

    def __str__(self):
        return str({"id": self.id, "name": self.name})
