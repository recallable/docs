from django.urls import path, re_path
from . import views

urlpatterns = [
    path("django/", views.DjangoView.as_view()),
    path("drf/", views.DrfAPIView.as_view()),
    path("index1/", views.IndexAPIView.as_view()),
    path("index2/", views.Index2APIVIew.as_view()),
]