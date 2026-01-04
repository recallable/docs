from django.views import View
from django.http.response import JsonResponse
from . import models


# Create your views here.
class UserView(View):
    def get(self, request):
        user_objs = models.User.objects2.all()
        print(user_objs)
        # # 查询出注册用户的中所有成年人（age >= 18）
        # user_objs = models.User.objects.filter(age__gte=18).all()
        # print(user_objs)

        # 扩展一些模型方法，可以直接在模型中写类方法，但是代码风格差异很大
        # user_objs = models.User.get_user()
        # print(user_objs)

        """当需要给模型扩展一些数据操作方法或者属性时，可以使用自定义模型模型管理器或者代理模型"""
        # user_objs = models.User.objects2.get_user_list()
        # print(user_objs)

        objs = models.Female.all()
        print(objs)
        objs = models.Male.all()
        print(objs)
        return JsonResponse({})