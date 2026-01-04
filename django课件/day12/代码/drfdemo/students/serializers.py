from rest_framework import serializers
from stuapi import models


class StudentSerializer(serializers.ModelSerializer):
    """学生信息的序列化器"""
    class Meta:
        model = models.Student
        fields = "__all__" # 转换模型的所有字段
