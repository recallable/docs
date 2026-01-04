from django.urls import path, re_path
from . import views

urlpatterns = [
    path("student/", views.StudentView.as_view()),
    path("s1/", views.Student1View.as_view()),
    path("s2/", views.Student2View.as_view()),
    path("s3/", views.Student3View.as_view()),
]