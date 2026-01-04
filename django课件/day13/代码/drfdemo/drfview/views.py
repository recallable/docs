from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from stuapi import models
from . import serializers


"""
POST /students/   添加一个学生信息
GET  /students/   获取所有学生信息

GET    /students/<pk>/  获取一个学生信息
PUT    /students/<pk>/  更新一个学生信息
DELETE /students/<pk>/  删除一个学生信息

一个路由对应一个视图类，所以我们可以把5个API分成2个类来完成
"""


# Create your views here.
class StudentAPIView(APIView):
    def get(self, request):
        """获取所有学生信息"""
        # 获取数据
        instance_objs = models.Student.objects.all()
        # 序列化，instance参数是QuerySet，必须声明many参数
        serializer = serializers.StudentModelSerializer(instance=instance_objs, many=True)
        # 返回结果
        return Response(serializer.data)

    def post(self, request):
        """添加一个学生信息"""
        # 接受客户端数据，并反序列化【验证、保存】
        serializer = serializers.StudentModelSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        # 返回结果
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class StudentInfoAPIView(APIView):
    def get(self, request, pk):
        """获取一个学生信息"""
        # 读取数据
        try:
            instance = models.Student.objects.get(pk=pk)
        except models.Student.DoesNotExist:
            return Response({"errors": "当前学生信息不存在！"}, status=status.HTTP_400_BAD_REQUEST)
        # 序列化
        serializer = serializers.StudentModelSerializer(instance=instance)
        # 返回结果
        return Response(serializer.data)

    def delete(self, request, pk):
        """删除一个学生信息"""
        # 删除数据
        models.Student.objects.filter(pk=pk).delete()
        # 返回结果
        return Response({}, status=status.HTTP_204_NO_CONTENT)

    def put(self, request, pk):
        """更新一个学生信息"""
        # 查询要更新的学生信息
        try:
            instance = models.Student.objects.get(pk=pk)
        except models.Student.DoesNotExist:
            return Response({"errors": "当前学生信息不存在！"}, status=status.HTTP_400_BAD_REQUEST)

        # 反序列化【校验、保存】，如果允许修改部分字段，则可以设置partial=True
        serializer = serializers.StudentModelSerializer(instance=instance, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        # 返回序列化结果
        return Response(serializer.data, status=status.HTTP_201_CREATED)


from rest_framework.generics import GenericAPIView


class StudentGenericAPIView(GenericAPIView):
    # queryset 设置当前视图类所有的视图方法中数据来源[QuerySet]
    queryset = models.Student.objects.all()
    # serializer_class 设置当前视图类所有视图方法中使用的公共序列化器
    serializer_class = serializers.StudentModelSerializer

    def get(self, request):
        """获取所有数据"""
        # 获取数据
        instance_objs = self.get_queryset()
        # 序列化
        serializer = self.get_serializer(instance=instance_objs, many=True)
        # 返回数据
        return Response(serializer.data)

    def post(self, request):
        """添加一条数据"""
        # 接受客户端数据，并反序列化【验证、保存】
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        # 返回结果
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class StudentInfoGenericAPIView(GenericAPIView):
    queryset = models.Student.objects
    serializer_class = serializers.StudentModelSerializer

    def get(self, request, pk):
        """获取一条数据"""
        # 读取数据
        # instance = models.Student.objects.get(pk=pk)
        # instance = self.get_queryset().get(pk=pk) # 上一句代码的简写
        instance = self.get_object()  # 上一句代码的简写
        # 序列化
        serializer = self.get_serializer(instance=instance)
        # 返回结果
        return Response(serializer.data)

    def put(self, request, pk):
        """更新一条数据"""
        # 获取要更新模型对象
        instance = self.get_object()
        # 反序列化
        # 反序列化【校验、保存】，如果允许修改部分字段，则可以设置partial=True
        serializer = self.get_serializer(instance=instance, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        # 返回结果
        return Response(serializer.data)

    def delete(self, request, pk):
        """删除一条数据"""
        # 删除数据
        self.get_object().delete()
        # 返回结果
        return Response({}, status=status.HTTP_204_NO_CONTENT)


"""
视图扩展类必须配合GenericAPIVIew来使用
ListModelMixin      -> list      获取多条数据
CreateModelMixin    -> create    添加一条数据
RetrieveModelMixin  -> retrieve  获取一条数据
UpdateModelMixin    -> update    更新一条数据
DestroyModelMixin   -> destroy   删除一条数据
"""

from rest_framework import mixins


class StudentMixinAPIView(GenericAPIView, mixins.ListModelMixin, mixins.CreateModelMixin):
    queryset = models.Student.objects.all()
    serializer_class = serializers.StudentModelSerializer

    def get(self, request):
        """获取所有数据"""
        return self.list(request)

    def post(self, request):
        """添加一条数据"""
        return self.create(request)


class StudentInfoMixinAPIView(GenericAPIView, mixins.RetrieveModelMixin, mixins.UpdateModelMixin, mixins.DestroyModelMixin):
    queryset = models.Student.objects.all()
    serializer_class = serializers.StudentModelSerializer

    def get(self, request, pk):
        """获取一条数据"""
        return self.retrieve(request, pk)

    def put(self, request, pk):
        """更新一条数据"""
        return self.update(request, pk)

    def delete(self, request, pk):
        """删除一条数据"""
        return self.destroy(request, pk)


"""
drf中了为了进一步简写视图代码，让开发者有更多选择的空间，基于GenericAPIView与视图扩展类进行组合，提供了9个视图子类：
GenericAPIView + mixins.ListModelMixin     --> ListAPIView     -> get        获取所有数据
GenericAPIView + mixins.CreateModelMixin   --> CreateAPIView   -> post       添加一条数据
GenericAPIView + mixins.RetrieveModelMixin --> RetrieveAPIView -> get        获取一条数据
GenericAPIView + mixins.UpdateModelMixin   --> UpdateAPIView   -> put/patch  更新一条数据
GenericAPIView + mixins.DestroyModelMixin  --> DestroyAPIView  -> delete     删除一条数据
GenericAPIView + mixins.ListModelMixin + mixins.CreateModelMixin      --> ListCreateAPIView         获取所有数据/添加一条数据
GenericAPIView + mixins.RetrieveModelMixin + mixins.UpdateModelMixin  --> RetrieveUpdateAPIView     获取/更新一条数据
GenericAPIView + mixins.RetrieveModelMixin + mixins.DestroyModelMixin --> RetrieveDestroyAPIView    获取/删除一条数据
GenericAPIView + mixins.RetrieveModelMixin + mixins.UpdateModelMixin + mixins.DestroyModelMixin --> RetrieveUpdateDestroyAPIView  获取/更新/删除一条数据

"""


from rest_framework import generics


# class StudentSonAPIView(generics.ListAPIView, generics.CreateAPIView):
class StudentSonAPIView(generics.ListCreateAPIView):
    """
    查询所有数据
    添加一条数据
    """
    queryset = models.Student.objects.all()
    serializer_class = serializers.StudentModelSerializer


# class StudentInfoSonAPIView(generics.RetrieveAPIView, generics.UpdateAPIView, generics.DestroyAPIView):
# class StudentInfoSonAPIView(generics.RetrieveUpdateAPIView, generics.DestroyAPIView):
# class StudentInfoSonAPIView(generics.RetrieveDestroyAPIView, generics.UpdateAPIView):
class StudentInfoSonAPIView(generics.RetrieveUpdateDestroyAPIView):
    """
    查询一条数据
    更新一条数据
    删除一条数据
    """
    queryset = models.Student.objects.all()
    serializer_class = serializers.StudentModelSerializer
