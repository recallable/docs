from . import views
from rest_framework import routers

router = routers.DefaultRouter()
router.register("student", views.StudentModelViewSet, basename="student")

urlpatterns = [

] + router.urls
