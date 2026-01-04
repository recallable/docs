from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status
from django.core.exceptions import ObjectDoesNotExist

"""
执行上下文[context]: 指程序运行到某一行时，解析器内部能提供给开发者所调用的程序相关环境信息
"""


def custom_exception_handler(exc, context):
    """
    自定义异常处理
    :param exc      本次发生的异常实例对象
    :param context  本次发生时的执行上下文[类似字典的对象，记录错误发生时python解析器能提供的关于本次错误的所有信息,例如错误发生的路径，行号，错误提示，发生的事件，视图]
    """
    print(context)  # {'view': <component.views.ExceptionAPIView object at 0x0000016D6664D060>, 'args': (), 'kwargs': {}, 'request': <rest_framework.request.Request: GET '/component/exc/'>}
    print(context['request'])  # <rest_framework.request.Request: GET '/component/exc/'>
    # 先调用drf的异常处理函数，让drf先处理
    response = exception_handler(exc, context)
    # 如果drf无法处理，那么我们自己处理
    if response is None:
        """当drf遇到无法处理的异常，就返回None，此时我们需要自己判断"""
        if isinstance(exc, ZeroDivisionError):
            response = Response({'detail': '0不能作为除数！'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        elif isinstance(exc, ObjectDoesNotExist):
            response = Response({'detail': '当前数据不存在！'}, status=status.HTTP_404_NOT_FOUND)
    # 返回结果
    return response
