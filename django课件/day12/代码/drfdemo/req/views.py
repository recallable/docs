from django.views import View
from django.http.response import JsonResponse
from django.http.request import HttpRequest
from django.core.handlers.wsgi import WSGIRequest


# Create your views here.
class DjangoView(View):
    """Django提供的视图类"""
    def get(self,request):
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
    def get(self,request):
        print("request=", request)
        """
        drf视图类提供的request，是drf自己独立声明的请求处理类，rest_framework.request.Request
        request= <rest_framework.request.Request: GET '/req/drf/?format=json'>
        """
        # 如果希望在drf视图中获取django的请求类
        print(request._request)  # <WSGIRequest: GET '/req/drf/'>

        # drf视图类中提供的Response是Django的HttpResponse响应类的子类，drf的Response在Django的响应类基础上，提供了多种不同的响应界面效果。json，web
        return Response({"msg": "ok"})
