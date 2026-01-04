from django.db import models


"""1对1的虚拟外键设置"""
class Student(models.Model):
    name = models.CharField(max_length=20, verbose_name="学生")
    age = models.SmallIntegerField(verbose_name="年龄")
    sex = models.BooleanField(default=True, verbose_name="性别")

    class Meta:
        db_table = "tb_student"
        verbose_name = "学生信息表"
        verbose_name_plural = verbose_name


class StudentProfile(models.Model):
    student = models.OneToOneField("Student", on_delete=models.CASCADE, db_constraint=False, verbose_name="学生")
    mobile = models.CharField(max_length=15, verbose_name="紧急电话")
    address = models.CharField(max_length=200, verbose_name="联系地址")

    class Meta:
        db_table = "tb_student_profile"
        verbose_name = "学生详情表"
        verbose_name_plural = verbose_name


"""1对多的虚拟外键设置"""


class Author(models.Model):
    name = models.CharField(max_length=20, db_index=True, verbose_name="姓名")
    age = models.IntegerField(verbose_name="年龄")
    sex = models.BooleanField(null=True, blank=True, default=None, verbose_name="性别")

    class Meta:
        db_table = 'tb_author'
        verbose_name = "作者信息"
        verbose_name_plural = verbose_name


class Article(models.Model):
    title = models.CharField(max_length=50, verbose_name="文章标题")
    content = models.TextField(null=True, verbose_name="文章内容")
    pubdate = models.DateTimeField(null=True, verbose_name="发布时间")
    created_time = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")
    updated_time = models.DateTimeField(auto_now=True, verbose_name="创建时间")
    author = models.ForeignKey("Author", on_delete=models.DO_NOTHING, db_constraint=False, verbose_name="作者")

    class Meta:
        db_table = "tb_article"
        verbose_name = "文章信息"
        verbose_name_plural = verbose_name


"""多对多的虚拟外键设置"""


class Teacher(models.Model):
    name = models.CharField(max_length=20, db_index=True, verbose_name="姓名")
    age = models.IntegerField(verbose_name="年龄")
    sex = models.BooleanField(null=True, blank=True, default=None, verbose_name="性别")
    # course = models.ManyToManyField("Course", related_name="teacher", db_constraint=False)

    class Meta:
        db_table = 'tb_teacher'
        verbose_name = "老师信息"
        verbose_name_plural = verbose_name


class Course(models.Model):
    name = models.CharField(max_length=20, db_index=True, verbose_name="课程名称")
    teacher = models.ManyToManyField("Teacher", related_name="course", db_constraint=False)

    class Meta:
        db_table = 'tb_course'
        verbose_name = "课程信息"
        verbose_name_plural = verbose_name


class Province(models.Model):
    name = models.CharField(max_length=50, verbose_name="省份")
    class Meta:
        db_table = "tb_province"
        verbose_name = "省份信息"
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.name


class City(models.Model):
    name = models.CharField(max_length=50, verbose_name="城市")
    province = models.ForeignKey("Province", on_delete=models.DO_NOTHING, verbose_name="省份")

    class Meta:
        db_table = "tb_city"
        verbose_name = "城市信息"
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.name


class Person(models.Model):
    firstname = models.CharField(max_length=10, verbose_name="姓")
    lastname = models.CharField(max_length=10, verbose_name="名")
    hometown = models.ForeignKey("City", on_delete=models.DO_NOTHING, related_name="hometown_peoples", verbose_name="家乡")
    living = models.ForeignKey("City", on_delete=models.DO_NOTHING, related_name="living_peoples", verbose_name="现居地")
    visitation = models.ManyToManyField("City", related_name="visit_peoples", verbose_name="旅游地")

    class Meta:
        db_table = "tb_person"
        verbose_name = "用户信息"
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.firstname + self.lastname


class PersonProfile(models.Model):
    mobile = models.CharField(max_length=20, verbose_name="联系电话")
    wechat = models.CharField(max_length=50, verbose_name="微信号")
    person = models.OneToOneField("Person", on_delete=models.CASCADE, related_name="profile")

    class Meta:
        db_table = "tb_person_profile"
        verbose_name = "用户详细信息"
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.person.firstname + self.person.lastname
