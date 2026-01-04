from django.urls import path
from . import views

urlpatterns = [
    path("home/", views.HomeAPIView.as_view()),
    path("home2/", views.Home2APIView.as_view()),
    path("xm/", views.LevelAPIView.as_view()),
    path("thrott/", views.ThrottingAPIView.as_view()),
    path("filter/", views.FilterAPIView.as_view()),
    path("order/", views.OrderAPIView.as_view()),
    path("stu/", views.StuListAPIView.as_view()),
    path("student/", views.StudentAPIView.as_view()),
    path("student2/", views.Student2APIView.as_view()),
    path("exc/", views.ExceptionAPIView.as_view()),
]