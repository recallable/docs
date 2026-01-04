# socket编程
# 基于wsgiref实现的web服务器

from wsgiref.simple_server import make_server


def index(request):
    print(request)
    return {"status": "200 ok", "content": "h2!!!"}

class View(object):
    def __init__(self):
        self.request = {}

    @classmethod
    def as_view(cls):
        def view(request):
            self = cls()
            self.request = request
            return self.dispatch()
        return view

    def dispatch(self):
        view = getattr(self, self.request['REQUEST_METHOD'].lower())
        return view(self.request)


class HomeView(View):
    def get(self, request):
        return {"status": "200 ok", "content": "HomeView/get"}
    def post(self,request):
        return {"status": "201 created", "content": "HomeView/post"}

urlpatterns = [
    # ("/", index),
    ("/", HomeView.as_view()),
]

def application(environ, start_response):
    """web应用程序"""
    # 判断请求
    # if environ['REQUEST_METHOD'] == "GET" and environ["PATH_INFO"] == "/":
    #     # 响应
    #     start_response('200 OK', [('Content-Type', 'text/html')])
    #     return [b'<h1>hi, python!!!!</h1>']
    # elif environ['REQUEST_METHOD'] == "POST" and environ["PATH_INFO"] == "/":
    #     # 响应
    #     start_response('201 OK', [('Content-Type', 'text/html')])
    #     return [b'<h1>hi, created!!!!</h1>']
    # else:
    #     # 响应
    #     start_response('404 Not Found', [('Content-Type', 'text/html')])
    #     return [b'<h1>Not Found</h1>']

    for url, view in urlpatterns:
        if environ["PATH_INFO"] == url[0]:
            response = view(environ)
            start_response(response['status'], [('Content-Type', 'text/html')])
            return [response['content'].encode()]
    else:
        # 响应
        start_response('404 Not Found', [('Content-Type', 'text/html')])
        return [b'<h1>Not Found</h1>']

if __name__ == '__main__':
    # 启动服务器 | 这个服务器负责与 wsgi 接口的 application 函数对接数据
    httpd = make_server('127.0.0.1', 8888, application)

    # 监听请求
    httpd.serve_forever()

    # 1. 监听8888端口,
    # 2. 把http请求根据WSGI协议将其转换到application中的environ参数, 然后调用application函数.
    # 3. wsgiref会把application函数提供的响应头设置转换为http协议的响应头,
    # 4. 把application的返回(return)作为响应体, 根据http协议,生成响应, 返回给浏览器.
