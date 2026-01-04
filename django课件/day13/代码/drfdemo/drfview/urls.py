from django.urls import path, re_path
from . import views

urlpatterns = [
    # APIView
    path("student/", views.StudentAPIView.as_view()),
    re_path(r"^student/(?P<pk>\d+)/$", views.StudentInfoAPIView.as_view()),
    # GenericAPIView
    path("student2/", views.StudentGenericAPIView.as_view()),
    re_path(r"^student2/(?P<pk>\d+)/$", views.StudentInfoGenericAPIView.as_view()),
    # GenericAPIView+mixins
    path("student3/", views.StudentMixinAPIView.as_view()),
    re_path(r"^student3/(?P<pk>\d+)/$", views.StudentInfoMixinAPIView.as_view()),
    # 视图子类
    path("student4/", views.StudentSonAPIView.as_view()),
    re_path(r"^student4/(?P<pk>\d+)/$", views.StudentInfoSonAPIView.as_view()),
]