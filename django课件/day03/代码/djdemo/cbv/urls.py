from django.urls import path
from . import  views

urlpatterns = [
    # django类视图的路由绑定
    # path("路径/", views.视图类名.as_view()) # as_view 获取客户端本次HTTP请求 POST,GET,put
    path("user/", views.UserView.as_view()),
    path("form/", views.FormView.as_view()),
]