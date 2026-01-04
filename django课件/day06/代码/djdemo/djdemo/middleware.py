"""
wsgiref 是python内置模块，提供给开发者在开发时，用于创建同步web服务器
asgiref 是python内置模块，提供给开发者在开发时，用于创建异步web服务器
"""
"""异步中间件"""


"""异步函数中间件"""
from asgiref.sync import iscoroutinefunction
# iscoroutinefunction 是python内置 判断当前参数是否是协程函数，如果是协程函数，则返回值为True，否则False


def simple_middleware(get_response):
    if iscoroutinefunction(get_response):
        async def middleware(request):
            response = await get_response(request)
            return response
    else:
        def middleware(request):
            response = get_response(request)
            return response
    return middleware


"""异步类中间件"""
from asgiref.sync import iscoroutinefunction, markcoroutinefunction
# markcoroutinefunction 把当前参数标记为协程函数


class SimpleMiddleware2:
    """异步中间件"""
    async_capable = True
    sync_capable = False

    def __init__(self, get_response):
        self.get_response = get_response
        if iscoroutinefunction(self.get_response):
            markcoroutinefunction(self)

    async def __call__(self, request):
        response = await self.get_response(request)
        return response

    async def process_request(self, request):
        print("视图执行之前!!")

    async def process_response(self, request, response):
        print("视图执行以后！！")
        return response
