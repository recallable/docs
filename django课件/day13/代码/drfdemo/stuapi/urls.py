from django.urls import path, re_path
from . import views

urlpatterns = [
    path("student/", views.StudentListAPIView.as_view()),
    re_path(r"^student/(?P<pk>\d+)/$", views.StudentInfoAPIView.as_view()),
]