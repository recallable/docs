from django.urls import path
from . import views


urlpatterns = [
    path("student/", views.StudentView.as_view()),
    path("student2/", views.Student2View.as_view()),
    path("index/", views.index),
    path("index2/", views.IndexView.as_view()),
    path("home/", views.HomeView.as_view()),
    # path("home1/", views.home1),
    # path("home2/", views.home2),
    path("home3/", views.home3),
    path("home4/", views.home4),
    path("home5/", views.home5),
    path("home6/", views.home6),
    path("home7/", views.home7),
    path("home8/", views.home8),
]