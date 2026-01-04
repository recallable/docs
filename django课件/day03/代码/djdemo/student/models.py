from django.db import models
"""
1. django中所有的模型，必须直接或间接继承models.Model模型基类
"""

"""
create table `student` (
    name verchar(15),
    key name(name),
    age smallint,
    sex tinyint default 1,
    class varchar(50) default "",
    key class(class),
    mobile varchar(20),
    constraint mobile unique (mobile)
    description longtext,
    status int default 1
)

"""


class BaseModel(models.Model):
    # auto_now_add 设置新建数据时，把当前时间戳作为默认值保存到当前字段中
    created_time = models.DateTimeField(auto_now_add=True, null=True, verbose_name="创建时间")
    # auto_now 设置更新数据时，把当前时间戳作为默认值保存到当前字段中
    updated_time = models.DateTimeField(auto_now=True, null=True, verbose_name="更新时间")

    class Meta:
        # 设置当前类为抽象模型，表示当前模型并不是一个真正的表，django就不会跟踪识别这个模型了。
        abstract = True


# Create your models here.
class Student(BaseModel):
    STATUS = (
        # (数据库值, "程序显示给外界看的提示文本"), # 模型对象.get_<字段名>_display() 获取提示文本
        (0, "正常"),
        (1, "未入学"),
        (2, "已毕业"),
    )
    # django模型中不需要自己单独声明主机，模型会自动创建主键ID，将来直接可以通过模型对象.id 或者 模型对象.pk就可以调用主键了。
    name = models.CharField(max_length=15, db_index=True, verbose_name="姓名")
    age = models.SmallIntegerField(default=0, verbose_name="年龄")
    sex = models.BooleanField(default=True, verbose_name="性别")
    classmate = models.CharField(max_length=50, db_column="class", default="", db_index=True, verbose_name="班级编号")
    mobile = models.CharField(max_length=20, unique=True, verbose_name="手机号码")
    description = models.TextField(blank=True, null=True, verbose_name="个性签名")
    status = models.IntegerField(choices=STATUS, default=1, null=True, verbose_name="毕业状态")

    class Meta:
        db_table = "student"
        verbose_name = "学生信息"
        verbose_name_plural = verbose_name

    def __str__(self):
        # 当使用print打印django模型对象时的输出内容，返回值必须是字符串，方法名固定
        return self.name
