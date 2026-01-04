from django.urls import path
from . import views

urlpatterns = [
    path("user1/", views.User1View.as_view()),
]