from rest_framework import serializers
from stuapi import models

class StudentModelSerializer(serializers.ModelSerializer):
    """学生信息的序列化器"""
    class Meta:
        model = models.Student
        fields = "__all__"
