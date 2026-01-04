##### 接收http请求报文的服务端

```python
import socket

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.bind(("127.0.0.1", 8000))
sock.listen(5)

while True:
    try:
        c, c_addr = sock.accept()
        context = c.recv(1024).decode("utf-8")
        print(context)
        c.close()
    except KeyboardInterrupt:
        break

sock.close()

```

##### 发送http请求报文的客户端

```python
import socket

sock = socket.socket(socket.AF_INET,socket.SOCK_STREAM)

msg = """POST / HTTP/1.1
User-Agent: PostmanRuntime/7.26.10
Accept: */*
Postman-Token: 522b0792-e19d-4913-a277-d491edf40ce1
Host: 127.0.0.1:8000
Accept-Encoding: gzip, deflate, br
Connection: keep-alive
Content-Length: 0

"""

sock.connect(('127.0.0.1', 8000))
sock.send(msg.encode())

```

##### 解析http请求报文服务端

```python
import socket
import json

class Request(object):
    def __init__(self, context):
        self.context = context
        self._line, self._request = self.context.split("\r\n", maxsplit=1)
        self._header, self._body = self._request.rsplit("\r\n\r\n")
        self.parse_line()
        self.parse_header()
        self.parse_body()

    def parse_line(self):
        """解析请求报文的首行内容"""
        self.method, self.path, self.http_version = self._line.split(" ")

    def parse_header(self):
        """解析请求报文的请求头"""
        self.header = dict([item.split(": ") for item in self._header.split("\r\n")])

    def parse_body(self):
        """解析情趣报文中的请求体"""
        self.body = self._body
        self.json = {}
        if "json" in self.header.get("Content-Type").lower():
            self.json = json.loads(self._body)

class Server(object):
    def __init__(self, address="0.0.0.0", port=8000):
        self.address = address
        self.port = port
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    def bind(self, address=None, port=None):
        if address is not None:
            self.address = address
        if port is not None:
            self.port = port

        self.server.bind((self.address, self.port))
        self.server.listen(5)

    def run(self):
        print("http server is running....")
        print(f"please open the browser: http://{self.address}:{self.port}")
        while True:
            try:
                self.client, self.client_addrinfo = self.server.accept()
                self.client_address, self.client_port = self.client_addrinfo
                context = self.client.recv(1024).decode("utf-8")
                self.request = Request(context)
                self.client.close()
            except KeyboardInterrupt:
                break
        self.close()

    def close(self):
        self.server.close()


if __name__ == '__main__':
    server = Server()
    server.bind(address="127.0.0.1", port=5001)
    server.run()
```



##### 响应http请求服务端

```python
import socket
import json


class Request(object):
    def __init__(self, context):
        self.context = context
        self.parse_line()
        self.parse_header()
        self.parse_body()

    def parse_line(self):
        """解析请求报文的首行内容"""
        self._line, self._request = self.context.split("\n", 1)
        self.method, self.path, self.http_version = self._line.split(" ")

    def parse_header(self):
        """解析请求报文的请求头"""
        lines = self._request.splitlines()
        self.header = {}
        for line in lines:
            res = line.split(": ", 1)
            if len(res) < 2:
                break
            self.header[res[0]] = res[1]

    def parse_body(self):
        res = self._request.split("\r\n\r\n", 1)
        if len(res) == 2:
            self._body = res[-1]
        elif len(res) < 2:
            self._body = self._request.split("\n\n", 1)[-1]

        self.json = {}
        if "json" in self.header.get("Content-Type", "").lower():
            self.json = json.loads(self._body)

        print(self._body)


class Response(object):
    def __init__(self):
        pass

    def __str__(self):
        return """HTTP/1.1 200 OK
Server: HttpServer
Content-Type: text/html;charset=utf-8
Connection: close

<h1>hello</h1>
"""


class Server(object):
    def __init__(self, address="0.0.0.0", port=8000):
        self.address = address
        self.port = port
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    def bind(self, address=None, port=None):
        if address is not None:
            self.address = address
        if port is not None:
            self.port = port

        self.server.bind((self.address, self.port))
        self.server.listen(5)

    def run(self):
        print("http server is running....")
        print(f"please open the browser: http://{self.address}:{self.port}")
        while True:
            try:
                self.client, self.client_addrinfo = self.server.accept()
                self.client_address, self.client_port = self.client_addrinfo
                context = self.client.recv(1024).decode("utf-8")
                self.request = Request(context)
                self.response = Response()
                self.client.send(self.response.__str__().encode("utf-8"))
                self.client.close()
            except KeyboardInterrupt:
                break
        self.close()

    def close(self):
        self.server.close()


if __name__ == '__main__':
    server = Server()
    server.bind(address="127.0.0.1", port=5001)
    # server.bind(address="127.0.0.1", port=5002)
    server.run()
```

##### 组装http响应报文的服务端

```python
import socket
import json


class Request(object):
    def __init__(self, context):
        self.context = context
        self.parse_line()
        self.parse_header()
        self.parse_body()

    def parse_line(self):
        """解析请求报文的首行内容"""
        self._line, self._request = self.context.split("\n", 1)
        self.method, self.path, self.http_version = self._line.split(" ")

    def parse_header(self):
        """解析请求报文的请求头"""
        lines = self._request.splitlines()
        self.header = {}
        for line in lines:
            res = line.split(": ", 1)
            if len(res) < 2:
                break
            self.header[res[0]] = res[1]

    def parse_body(self):
        res = self._request.split("\r\n\r\n", 1)
        if len(res) == 2:
            self._body = res[-1]
        elif len(res) < 2:
            self._body = self._request.split("\n\n", 1)[-1]

        self.json = {}
        if "json" in self.header.get("Content-Type", "").lower():
            self.json = json.loads(self._body)


class Response(object):
    STATUS = {
        200: "OK"
    }

    def __init__(self, content, status_code, headers=None, content_type=None):
        self._status_code = status_code
        self._reason = self.STATUS[status_code]
        if headers is not None:
            self._headers = headers
        self.content = content
        self.content_type = content_type

    def get_request(self, request):
        self.request = request

    def parse_line(self):
        """组装响应报文的响应行"""
        self._line = f"{self.request.http_version} {self._status_code} {self._reason}"

    def parse_header(self):
        """组装响应报文的响应头"""
        if self.content_type is None:
            self.content_type = self.request.header.get("Content-Type", "text/html")
        self.headers = {
            "Server": "HttpServer",
            "Content-Type": self.content_type,
        }

        self._headers = ""
        for key,value in self.headers.items():
            self._headers += f"{key}: {value}\n"

    def parse_body(self):
        """组装响应报文的响应体"""
        self._body = self.content

    def __str__(self):
        self.parse_line()
        self.parse_header()
        self.parse_body()
        if self._body:
            return f"""{self._line}\n{self._headers}\n\n{self._body}"""
        return f"""{self._line}\n{self._headers}"""


class Server(object):
    def __init__(self, address="0.0.0.0", port=8000):
        self.address = address
        self.port = port
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    def bind(self, address=None, port=None):
        if address is not None:
            self.address = address
        if port is not None:
            self.port = port

        self.server.bind((self.address, self.port))
        self.server.listen(5)

    def run(self):
        print("http server is running....")
        print(f"please open the browser: http://{self.address}:{self.port}")
        while True:
            try:
                self.client, self.client_addrinfo = self.server.accept()
                self.client_address, self.client_port = self.client_addrinfo
                context = self.client.recv(1024).decode("utf-8")
                self.request = Request(context)
                self.response = Response("<h1>hello!!</h1>", 200)
                self.response.get_request(self.request)
                self.client.send(self.response.__str__().encode("utf-8"))
                self.client.close()
            except KeyboardInterrupt:
                break
        self.close()

    def close(self):
        self.server.close()


if __name__ == '__main__':
    server = Server()
    # server.bind(address="127.0.0.1", port=5001)
    server.bind(address="127.0.0.1", port=5002)
    server.run()

```



##### 实现路由分发

```python
import socket
import json
from http import server

class Request(object):
    def __init__(self, context):
        self.context = context
        self.parse_line()
        self.parse_header()
        self.parse_body()

    def parse_line(self):
        """解析请求报文的首行内容"""
        self._line, self._request = self.context.split("\n", 1)
        self.method, self.path, self.http_version = self._line.split(" ")
        self.http_version = self.http_version.strip()
    def parse_header(self):
        """解析请求报文的请求头"""
        lines = self._request.splitlines()
        self.header = {}
        for line in lines:
            res = line.split(": ", 1)
            if len(res) < 2:
                break
            self.header[res[0]] = res[1]

    def parse_body(self):
        res = self._request.split("\r\n\r\n", 1)
        if len(res) == 2:
            self._body = res[-1]
        elif len(res) < 2:
            self._body = self._request.split("\n\n", 1)[-1]

        self.json = {}
        if "json" in self.header.get("Content-Type", "").lower():
            self.json = json.loads(self._body)


class Response(object):
    STATUS = {
        200: "OK",
        201: "Created",
        404: "Not Found",
        405: "Method Not Allowed",
    }

    def __init__(self, content="", status_code=200, headers=None, content_type=None):
        self._status_code = status_code
        self._reason = self.STATUS[status_code]
        if headers is not None:
            self._headers = headers
        self.content = content
        self.content_type = content_type

    def get_request(self, request):
        self.request = request

    def parse_line(self):
        """组装响应报文的响应行"""
        self._line = fr"{self.request.http_version} {self._status_code} {self._reason}"

    def parse_header(self):
        """组装响应报文的响应头"""
        if self.content_type is None:
            self.content_type = self.request.header.get("Content-Type", "text/html;charset=utf-8")
        self.headers = {
            "Server": "HttpServer",
            "Content-Type": self.content_type,
        }

        self._headers = ""
        for key,value in self.headers.items():
            self._headers += f"{key}: {value}\n"

    def parse_body(self):
        """组装响应报文的响应体"""
        self._body = self.content

    def __str__(self):
        self.parse_line()
        self.parse_header()
        self.parse_body()
        if self._body:
            return f"""{self._line}\n{self._headers}\n\n{self._body}"""
        return f"""{self._line}\n{self._headers}"""


class Router(object):
    def __init__(self, url, handle, methods):
        self.url = url
        self.handle = handle
        self.methods = methods

    def __str__(self):
        return f"<Router url={self.url} methods={self.methods} handle={self.handle.__name__}>"

class Server(object):
    def __init__(self, address="0.0.0.0", port=8000, routes=None):
        self.address = address
        self.port = port
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.routes = []
        if routes is not None:
            self.routes += routes  # 收集所有的url地址与处理程序[函数。类方法]之间的路由关系

    def bind(self, address=None, port=None):
        if address is not None:
            self.address = address
        if port is not None:
            self.port = port

        self.server.bind((self.address, self.port))
        self.server.listen(5)

    def run(self):
        print("http server is running....")
        print(f"please open the browser: http://{self.address}:{self.port}")
        while True:
            try:
                self.client, self.client_addrinfo = self.server.accept()
                self.client_address, self.client_port = self.client_addrinfo
                context = self.client.recv(1024).decode("utf-8")
                if context:
                    self.request = Request(context)
                    self.response = self.dispatch()
                    self.response.get_request(self.request)
                    self.client.send(self.response.__str__().encode("utf-8"))
                self.client.close()
            except KeyboardInterrupt:
                break
        self.close()

    def dispatch(self):
        """路由分发机制"""
        for route in self.routes:
            if self.request.path == route.url:
                if self.request.method in route.methods:
                    return route.handle(self.request)
                else:
                    return Response(status_code=405)
        else:
            return Response(status_code=404)

    def close(self):
        self.server.close()

def index(request):
    return Response("index", 200)


def login(request):
    return Response("login", 200)

def create(request):
    return Response("<h1>创建成功</h1>", 201)

urlparrents = [
    Router("/", index, methods=["GET"]),
    Router("/login", login, methods=["POST", "GET"]),
    Router("/create", create, methods=["POST"])
]

if __name__ == '__main__':
    server = Server(routes=urlparrents)
    # server.bind(address="127.0.0.1", port=5001)
    server.bind(address="127.0.0.1", port=5002)
    server.run()

```



##### 实现HTML模板加载

```python
import socket
import json


class Request(object):
    def __init__(self, context):
        self.context = context
        self.parse_line()
        self.parse_header()
        self.parse_body()

    def parse_line(self):
        """解析请求报文的首行内容"""
        self._line, self._request = self.context.split("\n", 1)
        self.method, self.path, self.http_version = self._line.split(" ")
        self.http_version = self.http_version.strip()
    def parse_header(self):
        """解析请求报文的请求头"""
        lines = self._request.splitlines()
        self.header = {}
        for line in lines:
            res = line.split(": ", 1)
            if len(res) < 2:
                break
            self.header[res[0]] = res[1]

    def parse_body(self):
        res = self._request.split("\r\n\r\n", 1)
        if len(res) == 2:
            self._body = res[-1]
        elif len(res) < 2:
            self._body = self._request.split("\n\n", 1)[-1]

        self.json = {}
        if "json" in self.header.get("Content-Type", "").lower():
            self.json = json.loads(self._body)


class Response(object):
    STATUS = {
        200: "OK",
        201: "Created",
        404: "Not Found",
        405: "Method Not Allowed",
    }

    def __init__(self, content=None, status_code=200, headers=None, content_type=None):
        self._status_code = status_code
        self._reason = self.STATUS[status_code]
        if headers is not None:
            self._headers = headers
        self.content = content
        self.content_type = content_type

    def get_request(self, request):
        self.request = request

    def parse_line(self):
        """组装响应报文的响应行"""
        self._line = fr"{self.request.http_version} {self._status_code} {self._reason}"

    def parse_header(self):
        """组装响应报文的响应头"""
        if self.content_type is None:
            self.content_type = self.request.header.get("Content-Type", "text/html;charset=utf-8")
        self.headers = {
            "Server": "HttpServer",
            "Content-Type": self.content_type,
        }

        self._headers = ""
        for key,value in self.headers.items():
            self._headers += f"{key}: {value}\n"

    def parse_body(self):
        """组装响应报文的响应体"""
        self._body = self.content

    def __str__(self):
        self.parse_line()
        self.parse_header()
        self.parse_body()
        if self._body:
            return f"""{self._line}\n{self._headers}\n\n{self._body}"""
        return f"""{self._line}\n{self._headers}"""

class HTMLResponse(Response):
    def __init__(self, document, data=None, status_code=200, headers=None, content_type=None):
        content = self.load_template(document, data)
        super().__init__(content, status_code, headers, content_type)

    def load_template(self, document, data):
        with open(document, "r") as f:
            content = f.read()
        for key,value in data.items():
            content = content.replace(f"{{{{{key}}}}}", value)
        return content

class JsonResponse(Response):
    def __init__(self, content, status_code=200, headers=None):
        if type(content) is not str:
            content = json.dumps(content)
        super().__init__(content, status_code, headers, content_type="application/json")


class Router(object):
    def __init__(self, url, handle, methods):
        self.url = url
        self.handle = handle
        self.methods = methods

    def __str__(self):
        return f"<Router url={self.url} methods={self.methods} handle={self.handle.__name__}>"


class Server(object):
    def __init__(self, address="0.0.0.0", port=8000, routes=None):
        self.address = address
        self.port = port
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)  # 就是它，在bind前加
        self.routes = []
        if routes is not None:
            self.routes += routes  # 收集所有的url地址与处理程序[函数。类方法]之间的路由关系

    def bind(self, address=None, port=None):
        if address is not None:
            self.address = address
        if port is not None:
            self.port = port

        self.server.bind((self.address, self.port))
        self.server.listen(5)

    def run(self):
        print("http server is running....")
        print(f"please open the browser: http://{self.address}:{self.port}")
        while True:
            try:
                self.client, self.client_addrinfo = self.server.accept()
                self.client_address, self.client_port = self.client_addrinfo
                context = self.client.recv(1024).decode("utf-8")
                if context:
                    self.request = Request(context)
                    self.response = self.dispatch()
                    self.response.get_request(self.request)
                    self.client.send(self.response.__str__().encode("utf-8"))
                self.client.close()
            except KeyboardInterrupt:
                break
        self.close()

    def dispatch(self):
        """路由分发机制"""
        for route in self.routes:
            if self.request.path == route.url:
                if self.request.method in route.methods:
                    return route.handle(self.request)
                else:
                    return Response(status_code=405)
        else:
            return Response(status_code=404)

    def close(self):
        self.server.close()

def index(request):
    return Response("index", 200)

def login(request):
    return JsonResponse({"name":"xiaoming", "age": 16}, 200)

def create(request):
    data = {
        "title1": "我的第1篇文章标题",
        "title2": "我的第2篇文章标题",
    }
    return HTMLResponse("templates/index.html", data=data, status_code=201)

urlparrents = [
    Router("/", index, methods=["GET"]),
    Router("/login", login, methods=["POST", "GET"]),
    Router("/create", create, methods=["GET"]),
]

if __name__ == '__main__':
    server = Server(routes=urlparrents)
    server.bind(address="127.0.0.1", port=5001)
    # server.bind(address="127.0.0.1", port=5002)
    server.run()

```





