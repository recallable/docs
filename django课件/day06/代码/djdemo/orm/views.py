from django.http.response import JsonResponse
from django.views import View
from . import models


# Create your views here.
class PersonView(View):
    def get1(self, request):
        """使用select_related来查询1对1 或多对1"""
        # 例如，查询用户张三丰的信息
        # person = models.Person.objects.filter(firstname="张", lastname="三丰").first()
        # print(person.profile.wechat)

        # 使用select_related优化上面的语句
        # # person = models.Person.objects.filter(firstname="张", lastname="三丰").all().select_related() # 这里查询了Person的所有外键，包括（city,province,profile等）
        # person = models.Person.objects.filter(firstname="张", lastname="三丰").all().select_related("profile")
        # print(person[0].profile.wechat)

        # 查询：张三丰的家乡是哪个省份
        person = models.Person.objects.filter(firstname="张", lastname="三丰").all().select_related("hometown__province")
        print(person[0].hometown.province.name)
        data = {}
        return JsonResponse(data, safe=False)

    def get(self,request):
        """使用prefetch_related优化多对多的查询"""
        # 查询所有人
        person_objs = models.Person.objects.all().prefetch_related("visitation")
        for person in person_objs:
            print(person.visitation.all())
        data = {}
        return JsonResponse(data, safe=False)