from django.urls import path, re_path
from . import views

urlpatterns = [
    path("django/", views.DjangoView.as_view()),
    path("drf/", views.DrfAPIView.as_view()),
]