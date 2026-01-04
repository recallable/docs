from rest_framework.permissions import BasePermission


"""
drf中所有权限类都必须直接或间接继承于rest_framework.permissions.BasePermission
而且，自定义权限类时必须声明2个方法之中至少1个：has_permission(self, request, view) 与 has_object_permission(self, request, view, obj) 方法，否则报错
"""


class CustomPermission(BasePermission):
    """自定义权限类"""
    def has_permission(self, request, view):
        """
        判断视图访问权限
        :param request drf提供的HTTP请求对象
        :param view    当前被访问的视图对象
        :return  必须是True或者False，True表示允许访问 False不允许访问
        """
        if int(request.query_params.get("level", 0)) >= 10:
            return True

    def has_object_permission(self, request, view, obj):
        """
        判断模型操作权限
        :param request drf提供的HTTP请求对象
        :param view    当前被访问的视图对象
        :param obj    当前视图中基于get_object调用的模型对象
        :return  必须是True或者False，True表示允许访问 False不允许访问
        """
        return True
