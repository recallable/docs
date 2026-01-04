from rest_framework import serializers
from stuapi import models

"""
drf中所有的序列化器必须直接或间接继承于 serializers.Serializer
serializers.Serializer 序列化器基类
serializers.ModelSerializer 序列化器模型类，是序列化器基类的子类，提供了关于模型的自动操作
在工作中，除了Serializer基类以外，最常用的序列化器类基类
"""


class Student1Serializer(serializers.Serializer):
    """学生数据的序列化器"""
    """字段类型声明，用于声明转换给客户端的数据格式"""
    # 字段名 = serializers.字段类型()
    id = serializers.IntegerField()
    name = serializers.CharField()
    age = serializers.IntegerField()
    sex = serializers.BooleanField()
    description = serializers.CharField()
    mobile = serializers.CharField()
    status = serializers.IntegerField()
    created_time = serializers.DateTimeField()
    updated_time = serializers.DateTimeField()

    """元数据"""
    # class Meta:
    #     model = "模型类名"
    #     fields = ["字段1","字段12", ...,]
    #     fields = "__all__"

    """校验数据"""
    # def validate(self, attrs): # 全部数据的校验,attrs等价于 request.body
    #     # 校验数据的代码
    #     return attrs # 必须有返回值
    #
    # def validated_<字段名>(self, data): # 校验单个指定字段的数据
    #     return data # 必须有返回值

    """模型操作"""
    # def create(self, validated_data): # validated_data 就是校验数据后的返回结果
    #     # 模型操作代码
    #     return 模型对象

    # def update(self, instance, validated_data): # instance 表示要修改的模型对象，validated_data 就是校验数据的返回结果
    #     # 模型操作代码
    #     return 模型对象


# def check_mobile(data):
#     """定义在序列化器类外部的校验函数"""
#     # print("check_mobile, data=", data)
#     ret = models.Student.objects.filter(mobile=data).first()
#     if ret:
#         raise serializers.ValidationError(code="mobile", detail="当前手机号已经被注册！")
#     return data  # 必须把数据返回，否则后续操作中序列化器无法获取校验后的结果


class StudentSerializer(serializers.Serializer):
    """学生数据的序列化器"""
    """字段类型声明，用于声明转换给客户端的数据格式"""
    # 字段名 = serializers.字段类型()
    id = serializers.IntegerField(read_only=True) # read_only=True 限制当前字段只能在序列化阶段（用户读取数据时）
    name = serializers.CharField(required=True, error_messages={"required": "姓名不能为空!"})  # required=True 表示当前字段必填
    age = serializers.IntegerField(required=True,max_value=99, min_value=1, error_messages={"max_value": "请填写真实年龄！", "min_value": "请填写真实年龄！"})
    sex = serializers.BooleanField()
    description = serializers.CharField()
    classmate = serializers.CharField(required=True)
    # mobile = serializers.CharField(required=True, validators=[check_mobile])
    mobile = serializers.CharField(required=True)
    status = serializers.IntegerField(required=True)
    created_time = serializers.DateTimeField(read_only=True)
    updated_time = serializers.DateTimeField(read_only=True)

    # def validate_mobile(self, data):
    #     """
    #     validate_<字段名>  # 针对指定字段进行验证
    #     # validate_mobile 表示 针对mobile字段进行单独的校验，mobile也可以换成其他字段。
    #     """
    #     print("data=", data)
    #     ret = models.Student.objects.filter(mobile=data).first()
    #     if ret:
    #         raise serializers.ValidationError(code="mobile", detail="当前手机号已经被注册！")
    #
    #     return data  # 必须把数据返回，否则后续操作中序列化器无法获取校验后的结果

    def validate(self, data):
        """
        validate  # 针对客户端提交的所有字段进行验证
        # validate_mobile 表示 针对mobile字段进行单独的校验，mobile也可以换成其他字段。
        """
        # print("data=", data)
        if not self.instance:
            ret = models.Student.objects.filter(mobile=data.get("mobile")).first()
        else:
            ret = models.Student.objects.exclude(id=self.instance.id).filter(mobile=data.get("mobile")).first()

        if ret:
            raise serializers.ValidationError(code="mobile", detail="当前手机号已经被注册！")
        return data  # 必须把数据返回，否则后续操作中序列化器无法获取校验后的结果

    def create(self, validated_data):
        """
        添加模型操作
        :validated_data 校验后的客户端数据，字典格式
        视图中使用序列化器对象的save方法会自动调用这个方法
        """
        instance = models.Student.objects.create(**validated_data)
        return instance

    def update(self, instance, validated_data):
        """
        更新模型操作
        :instance 当前本次要修改的模型对象
        :validated_data 校验后的客户端数据，字典格式
        """
        # request = validated_data.pop("request")
        # print(request.META.get('REMOTE_ADDR'))
        for field, value in validated_data.items():
            setattr(instance, field, value)

        # 模型的save方法，是ORM提供的。
        instance.save()
        return instance


class StudentModelSerializer(serializers.ModelSerializer):
    # 字段声明

    # 元数据
    class Meta:
        model = models.Student
        # fields = ["id", "name", "age", "sex", "description", "classmate", "mobile", "status", "created_time", "updated_time"]
        fields = "__all__"
        # read_only_fields = ["id", "created_time", "updated_time"]  # 选填，只读字段列表，表示设置这里的字段只会在序列化阶段采用
        extra_kwargs = {
            # "字段名": {
            #     "选项": 值,
            #     "选项": 值,
            #      ...
            # },
            "name": {
                "error_messages": {"required": "姓名不能为空!"}
            },
            "age": {
                "max_value": 99,
                "min_value": 1,
            }
        }
