from django.urls import path, re_path
from . import views

"""使用路由集注册生成视图集的路由信息"""
from rest_framework import routers
simple_router = routers.SimpleRouter()
simple_router.register(prefix="student11", viewset=views.StudentModelViewSet, basename="student11")

default_router = routers.DefaultRouter()
default_router.register(prefix="student12", viewset=views.StudentModelViewSet, basename="student12")


urlpatterns = [
    # # APIView
    # path("student/", views.StudentAPIView.as_view()),
    # re_path(r"^student/(?P<pk>\d+)/$", views.StudentInfoAPIView.as_view()),
    # # GenericAPIView
    # path("student2/", views.StudentGenericAPIView.as_view()),
    # re_path(r"^student2/(?P<pk>\d+)/$", views.StudentInfoGenericAPIView.as_view()),
    # # GenericAPIView+mixins
    # path("student3/", views.StudentMixinAPIView.as_view()),
    # re_path(r"^student3/(?P<pk>\d+)/$", views.StudentInfoMixinAPIView.as_view()),
    # # 视图子类
    # path("student4/", views.StudentSonAPIView.as_view()),
    # re_path(r"^student4/(?P<pk>\d+)/$", views.StudentInfoSonAPIView.as_view()),
    # # 实现代码再一次简化
    # path("student5/", views.StudentView.as_view()),
    # re_path(r"^student5/(?P<pk>\d+)/$", views.StudentInfoView.as_view()),
    # # ViewSet视图集
    # path("student6/", views.StudentViewSet.as_view({
    #     # "http请求方法小写": "视图方法名",
    #     "get": "get_all",
    #     "post": "add",
    # })),
    # re_path(r"^student6/(?P<pk>\d+)/$", views.StudentViewSet.as_view({
    #     "get": "get_one",
    #     "put": "put",
    #     "delete": "delete",
    # })),
    # re_path("student6/top/", views.StudentViewSet.as_view({
    #     "get": "top_5",
    # })),
    # # GenericViewSet通用视图集
    # path("student7/", views.StudentGenericViewSet.as_view({
    #     "get": "list",
    #     "post": "create",
    # })),
    # re_path(r"^student7/(?P<pk>\d+)/$", views.StudentGenericViewSet.as_view({
    #     "get": "retrieve",
    #     "put": "update",
    #     "delete": "destroy",
    # })),
    # re_path("student7/top/", views.StudentGenericViewSet.as_view({
    #     "get": "top_5",
    # })),
    # # GenericViewSet通用视图集 + Mixins视图扩展类
    # path("student8/", views.StudentMixinViewSet.as_view({
    #     "get": "list",
    #     "post": "create",
    # })),
    # re_path(r"^student8/(?P<pk>\d+)/$", views.StudentMixinViewSet.as_view({
    #     "get": "retrieve",
    #     "put": "update",
    #     "delete": "destroy",
    # })),
    # # ModelViewSet
    # path("student9/", views.StudentModelViewSet.as_view({
    #     "get": "list",
    #     "post": "create",
    # })),
    # re_path(r"^student9/(?P<pk>\d+)/$", views.StudentModelViewSet.as_view({
    #     "get": "retrieve",
    #     "put": "update",
    #     "delete": "destroy",
    # })),
    # # ReadOnlyModelViewSet
    # path("student10/", views.StudentROModelViewSet.as_view({
    #     "get": "list",
    # })),
    # re_path(r"^student10/(?P<pk>\d+)/$", views.StudentROModelViewSet.as_view({
    #     "get": "retrieve",
    # })),

] + simple_router.urls + default_router.urls
# print(" simple_router.urls=",  simple_router.urls)
# print("urlpatterns=", urlpatterns)
# print('simple_router=', default_router.urls)

# print("default_router.urls=",  default_router.urls)
# print("urlpatterns=", urlpatterns)
# print('default_router=', default_router.urls)
