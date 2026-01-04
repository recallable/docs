def simple_middleware(get_response):
    """
    simple_middleware 外层函数，主要是在请求阶段执行的。
    param: get_response，我们可以理解为视图本身
    """
    def middleware(request):
        """
        middleware 内层函数，会在视图调用前执行
        """
        print("视图执行之前，编写中间件的代码....")
        # 记录访问用户记录的信息,识别判断黑名单,白名单,判断用户是否登录, 判断用户是否拥有访问权限.....
        print(request.headers) # 例如判断用户身份，从请求头提取jwt token
        print(request.META.get("REMOTE_ADDR"), request.path) # 记录用户的访问历史和访问来源。

        response = get_response(request)  # response 就是视图执行的结果

        print("视图执行之后，编写中间件的代码....")
        # 记录用户的操作历史,访问历史,日志记录, 资源的回收...
        return response

    return middleware


from django.utils.deprecation import MiddlewareMixin
# Mixin 表示当前类是一个混入类，扩展类，混入类的作用就是保存一些类的公共方法。

# 类中间件中提供了5个基本钩子方法，方法名是固定的，一旦实现了这些方法，会在请求与响应过程中按指定的顺序分别执行。
# process_request(self, request)  # 不需要要return返回值

class SimpleMiddleware(MiddlewareMixin):
    def process_request(self, request):
        # 方法名是固定的,该方法会在用户请求访问路由解析完成以后,调用视图之前自动执行
        # 用途：权限,路由分发,cdn,用户身份识别,白名单,黑名单...

        print("1. 视图执行之前，会自动执行 process_request....")
        # print(request.headers)
        # 注意,此方法不能使用return,使用则报错!!!

    def process_view(self, request,view_func, view_args, view_kwargs):
        print("2. 视图接收参数以后，视图代码执行之前，会自动执行 process_view")
        # 用途：进行缓存处理,识别参数,根据参数查询是否建立缓存

        # 注意：
        #    当前方法可以返回response对象, 如果返回response对象以后,则当前对应的视图函数将不会被执行
        #    也可以不返回response,则默认返回None, django就会自动执行视图函数

    def process_response(self, request, response):
        print("5. 视图执行以后，会自动执行 process_response") # 3是视图
        # 用途：记录操作历史, 记录访问历史,修改返回给客户端的数据, 建立缓存

        # 必须返回response对象,否则报错!!
        return response

    def process_exception(self, request, exception):
        print(exception)
        # 用途：进行异常的处理或者记录错误日志
        print("4. 视图执行过程中，如果视图出现异常，则会自动执行 process_exception，否则process_exception不会被执行。")

    def process_template_response(self, request, response):
        # 用途：建立静态化HTML页面缓存
        print("6. 视图执行过程中，如果视图调用了template模板，就会自动执行 process_template_response")
        return response
