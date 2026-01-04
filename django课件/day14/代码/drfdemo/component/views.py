from rest_framework.views import APIView
from rest_framework.response import Response
from . import authentication


# Create your views here.
class HomeAPIView(APIView):
    # 设置认证类，在视图中局部设置自定义认证类
    authentication_classes = [authentication.CustomAuthentication]
    def get(self, request):
        """
        如果用户没有登陆，或者request.user无法获取用户的认证信息，则request.user的值是匿名用户：AnonymousUser
        如果用户已经登陆，经过中间件的处理以后，request.user的值是当前登陆用户的模型对象
        """
        user = request.user
        print(user, type(user))
        """
        未登录用户：
        AnonymousUser <class 'django.contrib.auth.models.AnonymousUser'>
        已登录用户：
        root <class 'django.utils.functional.SimpleLazyObject'> # 运行时结果就是用户模型auth.models.User
        """
        if user.id:
            print(user.username, user.first_name, user.last_name)
        """
        root 比尔 盖茨
        """
        return Response({"msg": "ok"})


from rest_framework import permissions
from rest_framework.generics import ListCreateAPIView
from stuapi import models
from sers import serializers


class Home2APIView(ListCreateAPIView):
    queryset = models.Student.objects.all()
    serializer_class = serializers.StudentModelSerializer
    # 设置访问权限
    # permission_classes = [permissions.IsAuthenticated] # 只允许登陆用户[包括管理员]访问
    # permission_classes = [permissions.IsAdminUser] # 只允许管理员访问【游客、普通用户不能访问】
    # permission_classes = [permissions.IsAuthenticatedOrReadOnly]  # 登录用户可以操作数据，但是游客只能看不能修改
    permission_classes = [permissions.AllowAny]  # 允许任何用户访问操作当前视图


from .permissions import CustomPermission


class LevelAPIView(APIView):
    permission_classes = [CustomPermission]

    def get(self, request):
        return Response({"msg": "VIP10->专属功能"})

from rest_framework import throttling


class ThrottingAPIView(APIView):
    # 针对当前视图使用throttling.AnonRateThrottle对游客访问限流
    # 针对当前视图使用throttling.UserRateThrottle对用户访问限流
    # throttle_classes = [throttling.AnonRateThrottle, throttling.UserRateThrottle]
    # 给指定视图设置限流命名空间，在配置文件中针对当前视图进行限流
    # throttle_classes = [throttling.ScopedRateThrottle]
    throttle_scope = "member"

    def get(self, request):
        return Response({"msg": "限流功能的视图"})


from rest_framework.generics import ListAPIView
from django_filters.rest_framework import DjangoFilterBackend

class FilterAPIView(ListAPIView):
    queryset = models.Student.objects.all()
    serializer_class = serializers.StudentModelSerializer
    # 在当前视图中设置过滤器
    filter_backends = [DjangoFilterBackend]
    # 设置允许客户端使用的过滤字段
    filterset_fields = ["sex", "age"]


from rest_framework.filters import OrderingFilter


class OrderAPIView(ListAPIView):
    queryset = models.Student.objects.all()
    serializer_class = serializers.StudentModelSerializer
    filter_backends = [OrderingFilter]
    ordering_filters = ["id", "age"]


class StuListAPIView(ListAPIView):
    """既要排序又要过滤"""
    queryset = models.Student.objects.all()
    serializer_class = serializers.StudentModelSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ["sex", "age"]
    ordering_filters = ["id", "age"]


from . import paginations


class StudentAPIView(ListAPIView):
    """数据分页: PageNumberPagination"""
    queryset = models.Student.objects.all()
    serializer_class = serializers.StudentModelSerializer
    # pagination_class的值只能是一个分页对象，
    pagination_class = paginations.StudentPagination


class Student2APIView(ListAPIView):
    """数据分页: LimitOffsetPagination"""
    queryset = models.Student.objects
    serializer_class = serializers.StudentModelSerializer
    pagination_class = paginations.StudentLimitPagination


class ExceptionAPIView(APIView):
    def get(self, request):
        # print(1/0) # 这句代码会抛出python异常 ZeroDivisionError
        models.Student.objects.get(pk=60000)
        return Response({"msg": "ok"})
