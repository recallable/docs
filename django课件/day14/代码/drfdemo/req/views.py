from django.views import View
from django.http.response import JsonResponse
from django.http.request import HttpRequest
from django.core.handlers.wsgi import WSGIRequest


# Create your views here.
class DjangoView(View):
    """Django提供的视图类"""
    def get(self, request):
        print("request=", request)
        """
        Django提供的视图类中的request是HttpRequest的子类WSGIRequest的实例对象
        request= <WSGIRequest: GET '/req/django/'>
        """
        return JsonResponse({"msg": "ok"})


from rest_framework.views import APIView
from rest_framework.response import Response
"""
drf中所有的视图类都是直接或间接继承于APIView，APIView是drf提供的视图基类，是基于Django的View视图基类上进行扩展的。
"""


class DrfAPIView(APIView):
    def get(self, request):
        print("request=", request)
        """
        drf视图类提供的request，是drf自己独立声明的请求处理类，rest_framework.request.Request
        request= <rest_framework.request.Request: GET '/req/drf/?format=json'>
        """
        # 如果希望在drf视图中获取django的请求类
        print(request._request)  # <WSGIRequest: GET '/req/drf/'>

        # drf视图类中提供的Response是Django的HttpResponse响应类的子类，drf的Response在Django的响应类基础上，提供了多种不同的响应界面效果。json，web
        return Response({"msg": "ok"})


"""
强调！！！
使用了drf的视图类，必须使用drf的请求与响应。同理，使用了django的视图了则使用Django的请求与响应。
Django --> View    ---> HttpRequest/HttpResponse/JsonResponse
Drf    --> APIView ---> Request/Response
在特殊情况下，drf的视图类可以使用HttpResponse返回结果，但是比较少见。
"""


class IndexAPIView(APIView):
    def get(self,request):
        # print(request.query_params) # 获取地址栏上的查询字符串，本质上就是Django的request.GET，所以任何的Http请求，只要地址栏有查询字符串，都可以使用。
        response = Response({"msg": "get"})
        # print(response.data)
        # print(response.status_code)
        return response

    def post(self, request):
        print(request.data)
        # print(request.data.dict())
        # 如果客户端提交的是表单数据，则可以使用dict方法，把QueryDict转换成普通字典
        # 如果客户端提交的数据json，则默认就是普通字典
        return Response({"msg": "post"})

    def put(self, request):
        print(request.data)
        return Response({"msg": "put"})

    def patch(self, request):
        print(request.data)
        return Response({"msg": "patch"})


from rest_framework import status

"""
在开发中，尽量不要出现太多纯数字表达的数据或者配置信息，尽量声明一个能让人一目了然的常量来代表这个纯数字！！！
"""


class Index2APIVIew(APIView):
    def get(self, request):
        if request.query_params.get("username") == "xiaoming":
            return Response({"msg": "欢迎超级管理员-小明"}, status=status.HTTP_200_OK)
        else:
            # return Response({"msg": "对不起，您没有权限访问当前界面"}, status=403)
            return Response({"msg": "对不起，您没有权限访问当前界面"}, status=status.HTTP_403_FORBIDDEN)

