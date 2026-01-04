from rest_framework.viewsets import ModelViewSet
from stuapi import models
from . import serializers


class StudentModelViewSet(ModelViewSet):
    queryset = models.Student.objects.all()
    serializer_class = serializers.StudentSerializer
