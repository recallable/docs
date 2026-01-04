from django.urls import path
from . import views

urlpatterns = [
    path("index/", views.index),
    path("index2/", views.index2),
    path("index3/", views.index3),
    path("user/", views.user),
    path("home/", views.home),
    path("goods/", views.goods),
    path("index6/", views.index6),
]
