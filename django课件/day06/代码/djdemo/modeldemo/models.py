from django.db import models
from django.db.models.base import Manager

class UserManager(Manager):
    def get_user_list(self):
        return self.filter(age__gte=18).all()


# Create your models here.
class User(models.Model):
    name = models.CharField(max_length=20, db_index=True, verbose_name="姓名")
    age = models.IntegerField(verbose_name="年龄")
    sex = models.BooleanField(null=True, blank=True, default=None, verbose_name="性别")
    # 覆盖设置了django默认的模型管理器
    objects2 = UserManager() # 模型的对象管理器，是否叫objects都不影响django取消内部的objects，因为我们自定义了

    class Meta:
        db_table = 'tb_user'
        verbose_name = "用户信息"
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.name

    @classmethod
    def get_user(cls):
        """获取成年人列表"""
        return cls.objects.filter(age__gte=18).all()


class Female(User):
    class Meta:
        proxy = True # 设置当前模型为代理模型，共享父模型的数据和操作方法

    @classmethod
    def all(cls):
        return cls.objects2.filter(sex=False).all()


class Male(User):
    class Meta:
        proxy = True

    @classmethod
    def all(cls):
        return cls.objects2.filter(sex=True).all()
