项目部署

~~~
请求流程：http://www.baidu.com
dns解析-》用户输入http://www.baidu.com-》根据域名查询服务器（唯一ip地址）-》nginx服务-》location配制找到项目location  /v1{ port:80  host:http://localhost:8000}
location /admin{ port:8080  host:http://localhost:8000/admin}=>django服务入口文件-》路由{"地址":视图}-》中间件（process_request）验证-》请求视图-》接口参数和数据库业务处理-》返回（process_response）-》ngnix-》请求页面
~~~

docker安装

CentOS 7 安装 Docker 的步骤如下：

关闭防火墙

~~~
sudo systemctl stop firewalld 
sudo systemctl disable firewalld
~~~

1. 卸载旧版本的 Docker（如果有）:

```
sudo yum remove docker \                  docker-client \                  docker-client-latest \                  docker-common \                  docker-latest \                  docker-latest-logrotate \                  docker-logrotate \                  docker-engine
```

1. 安装 Docker 依赖的软件包:

```
sudo yum install -y yum-utils
```

1. 设置 Docker 仓库:

```
sudo yum-config-manager \    --add-repo \    https://download.docker.com/linux/centos/docker-ce.repo
```

1. 安装 Docker Engine-Community:

```
sudo yum install docker-ce docker-ce-cli containerd.io
```

1. 更新镜像

   ~~~
   sudo mkdir -p /etc/docker
   sudo tee /etc/docker/daemon.json <<-'EOF'
   {
     "registry-mirrors": ["https://docker.m.daocloud.io"]
   }
   EOF
   sudo systemctl daemon-reload
   sudo systemctl restart docker
   ~~~

   

2. 启动 Docker 服务:

```
sudo systemctl start docker
```

1. 验证 Docker 是否正确安装:

```
sudo docker run hello-world
```

这些命令应以 root 用户或使用 sudo 执行。每一步都需要网络连接以从 Docker 仓库下载所需的包。

~~~
服务器上安装项目所需要的环境-》python manager.py runserver测试服务，不稳定，支持的并发访问少，只能用于测试-》wsgi，gunico部署-》nginx

http://jy.com/
jy.com通过域名解析服务器查询到ip地址-》198.168.1.1-》服务器上安装ngnix-》用ngnix代理gunico服务-》gunico启动django项目

~~~

### **4.1** nginx

~~~
域名-》展示一个网页
域名解析服务器上  域名绑定服务器Ip地址
在服务器上安排nginx服务-》nginx配制文件中配制，代理项目

~~~

~~~
域名 http://www.baidu.com
服务器  192.168.0.1

dns解析服务器把域名和服务器绑定，用户访问域名--》通过dns解析找到ip地址-》服务nginx服务-》配制文件中有location指定端口号、django\flask\fastapi服务-》路由-》中间件-》process_request-》数据验证-》通过路由进入到视图-》数据库-》返回——》process_response中间件-》返回到nginx

~~~

#### 4.1.1nginx介绍

Nginx 是一个很强大的高性能[Web](https://baike.baidu.com/item/Web/150564)和[反向代理](https://baike.baidu.com/item/反向代理)服务，它具有很多非常优越的特性：

在连接高并发的情况下，Nginx是[Apache](https://baike.baidu.com/item/Apache/6265)服务不错的替代品：Nginx在美国是做虚拟主机生意的老板们经常选择的软件平台之一。能够支持高达 5万 个并发连接数的响应

~~~
1、轮询（默认）
每个请求按时间顺序逐一分配到不同的后端服务器，如果后端服务器down掉，能自动剔除。

upstream backserver {
    server 192.168.0.14;
    server 192.168.0.15;
    server 192.168.0.19;
}


2、权重 weight(服务器性能配制不一样，网络、带宽、内存、硬盘、CPU)
指定轮询几率，weight和访问比率成正比，用于后端服务器性能不均的情况。

upstream backserver {
    server 192.168.0.14 weight=3;
    server 192.168.0.15 weight=7;
}


3、ip_hash（ IP绑定）
上述方式存在一个问题就是说，在负载均衡系统中，假如用户在某台服务器上登录了，那么该用户第二次请求的时候，因为我们是负载均衡系统，每次请求都会重新定位到服务器集群中的某一个，那么已经登录某一个服务器的用户再重新定位到另一个服务器，其登录信息将会丢失，这样显然是不妥的。

我们可以采用ip_hash指令解决这个问题，如果客户已经访问了某个服务器，当用户再次访问时，会将该请求通过哈希算法，自动定位到该服务器。

每个请求按访问ip的hash结果分配，这样每个访客固定访问一个后端服务器，可以解决session的问题。

upstream backserver {
    ip_hash;
    server 192.168.0.14:88;
    server 192.168.0.15:80;
}


4、fair（第三方插件）
按后端服务器的响应时间来分配请求，响应时间短的优先分配。

upstream backserver {
    server server1;
    server server2;
    fair;
}


5、url_hash（第三方插件）
按访问url的hash结果来分配请求，使每个url定向到同一个后端服务器，后端服务器为缓存时比较有效。

upstream backserver {
    server squid1:3128;
    server squid2:3128;
    hash $request_uri;
    hash_method crc32;
}
~~~

#### 4.1.2 nginx反向代理

反向代理服务器决定哪台服务器提供服务。返回代理服务器不提供服务器。只是请求的转发。

<img src="/Users/hanxiaobai/Downloads/python/p8/课件/用所选项目新建的文件夹/images/27.png">

<img src="/Users/hanxiaobai/Downloads/python/p8/课件/用所选项目新建的文件夹/images/28.png">

~~~
htttp://asdfsf.com/users

htttp://asdfsf.com/orders

C服务器处理-》网关分发  {"users":'192.168.1.1',"orders":"192.168.1.2"}

用户模块

商品模块

订单

http://localhost:8000/users      192.168.1.1
http://localhost:8000/course     192.168.1.2
http://localhost:8000/orders     192.168.1.3
~~~

配制文件优化

1. **调整 worker 进程数**：将`worker_processes`设置为服务器的 CPU 核心数或略大于核心数，以充分利用服务器资源，提高并发处理能力。例如，对于 4 核 CPU，可设置为`worker_processes 4;`。

2. **优化 worker 连接数**：通过`worker_connections`指令设置每个 worker 进程的最大连接数，根据服务器性能和内存情况合理调整，一般建议设置为`1024`的倍数，如`worker_connections 4096;`。

3. **启用高效的事件驱动模型**：使用`use epoll;`指令启用 epoll 事件驱动模型（适用于 Linux 系统），以提高 Nginx 处理大量并发连接的效率。

   ~~~
   select 
   轮询机制，1024
   poll
   轮询机制，没有限制
   epoll
   fd文件标识方式
   任务-》追踪，-》获取到结果，放到已经就绪队列
   执行的时候只访问已经就业队列
   ~~~

   

4. **设置合适的缓存**：利用`proxy_cache_path`和`proxy_cache`指令配置缓存，将经常访问的静态资源或动态内容缓存到内存或磁盘中，减少后端服务器的负载，提高响应速度。

5. **优化缓存时间**：根据业务需求，通过`proxy_cache_valid`指令设置不同状态码的缓存有效时间，如`proxy_cache_valid 200 302 60m; proxy_cache_valid 404 10m;`，分别对`200`、`302`状态码的响应缓存 60 分钟，对`404`状态码的响应缓存 10 分钟。

6. **开启压缩**：使用`gzip on;`指令开启 HTTP 压缩，可有效减少网络传输的数据量，提高页面加载速度。同时，可以通过`gzip_types`指令指定需要压缩的文件类型，如`gzip_types text/plain text/css application/javascript;`。

7. **配置访问日志格式**：合理设置访问日志格式，通过`log_format`指令定义日志字段，以便更好地分析服务器访问情况，例如`log_format main '$remote_addr - $remote_user [$time_local] "$request" ' '$status $body_bytes_sent "$http_referer" ' '"$http_user_agent" "$http_x_forwarded_for"';`。

8. **优化日志轮转**：配置日志轮转，避免日志文件过大影响系统性能。可以使用`rotate`参数设置日志文件的轮转周期，如`rotate 7;`表示每周轮转一次日志。

9. **设置 Keep-Alive**：通过`keepalive_timeout`指令设置 Keep - Alive 连接的超时时间，保持连接活跃，减少连接建立和销毁的开销，例如`keepalive_timeout 65;`。

10. **调整 TCP 缓冲区大小**：使用`sendfile on;`指令启用`sendfile`系统调用，提高文件传输效率。同时，可以通过`tcp_nopush on;`和`tcp_nodelay on;`指令优化 TCP 缓冲区，减少网络延迟。

11. **限制请求速率**：利用`limit_req_zone`和`limit_req`指令限制客户端的请求速率，防止恶意攻击或大量并发请求导致服务器过载，例如`limit_req_zone $binary_remote_addr zone=one:10m rate=10r/s;`表示限制每个 IP 地址每秒最多发起 10 个请求。

12. **限制连接数**：通过`limit_conn_zone`和`limit_conn`指令限制每个 IP 地址的连接数，如`limit_conn_zone $binary_remote_addr zone=perip:10m; limit_conn perip 100;`表示每个 IP 地址最多允许 100 个连接。

13. **配置错误页面**：使用`error_page`指令自定义错误页面，为用户提供友好的错误提示信息，同时也有助于提高网站的安全性和用户体验，例如`error_page 404 /404.html;`。

14. **优化虚拟主机配置**：对于多个虚拟主机，合理分配资源，避免资源竞争。可以为每个虚拟主机设置独立的`server`块，并根据业务需求配置不同的参数。

15. **分离静态资源和动态资源**：将静态资源（如图片、CSS、JavaScript 文件）和动态资源（如 PHP 脚本、Python 应用）分开部署，通过 Nginx 的`location`指令分别进行处理，提高服务器性能和响应速度。

16. **配置 SSL/TLS 优化**：如果使用 HTTPS，要确保 SSL/TLS 配置的安全性和性能。选择合适的加密算法和协议版本，例如使用`ssl_protocols TLSv1.2 TLSv1.3;`指定支持的 TLS 协议版本，并配置`ssl_ciphers`指令选择强加密算法。

17. **启用 HTTP/2**：如果服务器和客户端都支持 HTTP/2 协议，启用`http2`选项可以提高性能，如`listen 443 ssl http2;`，它可以实现多路复用、头部压缩等功能，减少延迟。

18. **优化`location`匹配顺序**：`Nginx`会按照`location`块的定义顺序进行匹配，将最常匹配的规则放在前面，以减少匹配时间，提高性能。

19. **设置`open_file_cache`**：通过`open_file_cache`指令设置文件缓存，缓存经常访问的文件描述符，减少文件打开的系统调用次数，提高性能，例如`open_file_cache max=1000 inactive=20s;`。

20. **监控 Nginx 状态**：配置`nginx_status`模块，通过`server`块中的`location`配置，如`location /nginx_status { stub_status on; access_log off; }`，可以查看 Nginx 的运行状态，包括连接数、请求数、处理请求的速率等信息，以便及时发现和解决问题。



centos7部署

nginx部署

~~~
 yum install nginx
 systemctl start nginx
 systemctl enable nginx
 systemctl stop nginx
~~~

docker部署

docker-nginx-commands.sh

~~~
# 1. 拉取Nginx镜像（默认最新版本）
docker pull nginx

# 如需指定版本，例如拉取1.25.3版本
# docker pull nginx:1.25.3

# 2. 查看已拉取的镜像
docker images | grep nginx

# 3. 运行Nginx容器
# 简单运行（仅测试用，容器停止后数据会丢失）
docker run --name my-nginx -p 80:80 -d nginx

# 推荐方式（挂载配置、日志和网站文件目录，数据持久化）
# 创建本地目录
mkdir -p /opt/nginx/conf /opt/nginx/logs /opt/nginx/html

# 复制容器内默认配置到本地（先启动一个临时容器）
docker run --name temp-nginx -d nginx
docker cp temp-nginx:/etc/nginx/nginx.conf /opt/nginx/conf/
docker cp temp-nginx:/etc/nginx/conf.d /opt/nginx/conf/
docker rm -f temp-nginx

# 启动正式容器并挂载目录
docker run --name my-nginx \
  -p 80:80 \
  -p 443:443 \
  -v /opt/nginx/conf/nginx.conf:/etc/nginx/nginx.conf \
  -v /opt/nginx/conf/conf.d:/etc/nginx/conf.d \
  -v /opt/nginx/logs:/var/log/nginx \
  -v /opt/nginx/html:/usr/share/nginx/html \
  --restart always \
  -d nginx

# 4. 查看容器运行状态
docker ps | grep nginx

# 5. 测试访问
# 在浏览器中输入服务器IP，应看到Nginx默认页面
# 或使用curl测试
curl http://localhost

# 6. 常用操作命令
# 停止容器
docker stop my-nginx

# 启动容器
docker start my-nginx

# 重启容器
docker restart my-nginx

# 进入容器内部
docker exec -it my-nginx /bin/bash

# 查看容器日志
docker logs my-nginx
    

~~~

~~~
docker exec -it my-nginx /bin/bash
cd /etc/nginx
vim nginx.conf报错
apt-get update
apt-get install -y vim


location / {
        proxy_pass http://47.122.18.138:5000/; #
        proxy_set_header Host $host;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }

~~~



本地下载压缩包远程拷到服务器

~~~
yum install wget -y
cd /home
mkdir soft
cd soft

直接下载：wget https://www.python.org/ftp/python/3.9.1/Python-3.9.1.tgz
远程复制：scp Python-3.9.1.tgz root@47.122.18.138:/home/soft


yum install -y gcc patch libffi-devel python-devel zlib-devel bzip2-devel openssl-devel ncurses-devel sqlite-devel readline-devel tk-devel gdbm-devel db4-devel libpcap-devel xz-devel

tar -zxvf Python-3.9.1.tgz
cd Python-3.9.1

mkdir -p /usr/local/python3


./configure --prefix=/usr/local/python3  # 指定安装目录为/opt/python39
make  &&  make install  # 相当于把源码包里面的代码编译成linux服务器可以识别的代码

#建立软链接
ln -s /usr/local/python3/bin/python3 /usr/bin/python39
ln -s /usr/local/python3/bin/pip3 /usr/bin/pip39

环境变量配制

vim /etc/profile

（2）按“I”，然后贴上下面内容：

# vim ~/.bash_profile

# .bash_profile

# Get the aliases and functions

if [ -f ~/.bashrc ]; then

. ~/.bashrc

fi

# User specific environment and startup programs

PATH=$PATH:$HOME/bin:/usr/local/python3/bin

export PATH

:wq保存
为了永久生效path设置，添加到/etc/profile全局环境变量配置文件中 ​ 重载配置文件/etc/profile
source /etc/profile


安装pip3
yum install python3-pip


pip install flask

cd /home/web
vi main.py
复制以下内容

from flask import Flask
 
app=Flask(__name__)
 
#定义视图
@app.route('/')
def index():
    #查询数据库
    return {"code":200,'status':'已发货'}
 
if __name__ == '__main__':
    app.run(host="0.0.0.0",port=5000)
    
    
    
    
    
 #写一个flask服务

from flask import Flask, request, jsonify
import pymysql

app = Flask(__name__)



@app.route('/execute_query', methods=['GET'])
def get_data():
    # 从查询参数中获取 SQL 查询
    sql_query = request.args.get('sql_query', default='', type=str)
    # 执行 SQL 查询并获取结果
  
    # 返回 JSON 格式的响应
    id，int 
region，string 
price (ten thousand yuan)，decimal 
configuration，string
size（square meters），decimal
unit_price（yuan），int
direction，string 
floor，string 
decoration，string 
others，string
    return jsonify([{"id":1,"region":},{},{}])


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)


pip3 install gunicorn

gunicorn -w 4 -b 0.0.0.0:5000 main:app

后台运行命令：nohup gunicorn -w 4 -b 0.0.0.0:5000 main:app &

nginx配制
vim /etc/nginx/nginx.conf
location / {
        proxy_pass http://47.122.18.138/:5000/; #
        proxy_set_header Host $host;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
    
docker stop my-nginx
docker start my-nginx

~~~

三台服务器

~~~python
192.168.0.1  负载均衡

192.168.0.2  自动化运维平台
192.168.0.3  自动化运维平台


1.在3台服务器上安装ngnix
docker pull nginx
docker run --name nginx -p 8080:80 -d nginx

2.在2和3上安装python



yum install wget -y
cd /home
mkdir soft
cd soft

wget https://www.python.org/ftp/python/3.9.1/Python-3.9.1.tgz

yum install -y gcc patch libffi-devel python-devel zlib-devel bzip2-devel openssl-devel ncurses-devel sqlite-devel readline-devel tk-devel gdbm-devel db4-devel libpcap-devel xz-devel

tar -zxvf Python-3.9.1.tgz
cd Python-3.9.1

mkdir -p /usr/local/python3
yum install gcc

./configure --prefix=/usr/local/python3  # 指定安装目录为/opt/python39
make   # 相当于把源码包里面的代码编译成linux服务器可以识别的代码
make install

#建立软链接
ln -s /usr/local/python3/bin/python3 /usr/bin/python39
ln -s /usr/local/python3/bin/pip3 /usr/bin/pip39



（1）vim /etc/profile

（2）按“I”，然后贴上下面内容：

# vim ~/.bash_profile

# .bash_profile

# Get the aliases and functions

if [ -f ~/.bashrc ]; then

. ~/.bashrc

fi

# User specific environment and startup programs

PATH=$PATH:$HOME/bin:/usr/local/python3/bin

export PATH

:wq保存
为了永久生效path设置，添加到/etc/profile全局环境变量配置文件中 ​ 重载配置文件/etc/profile
source /etc/profile


安装pip3
yum install python3-pip

tornado
pip3 install tornado

#写tornado代码
#运行

pip3 install flask

main.py
python3 main.py

pip3 install gunicorn
gunicorn test:app
gunicorn -w 4 -b 0.0.0.0:5000 main:app

docker exec -it nginx /bin/bash 
vim /etc/nginx/conf.d/default.conf
location / {
        proxy_pass /dist/index.html; #
        proxy_set_header Host $host;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }

location /api {
        proxy_pass http://43.143.162.69:8000; #
        proxy_set_header Host $host;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
    
service nginx restart
docker stop nginx
docker start nginx
    
apt-get update && apt-get install procps
ps -aux
~~~

安装django

~~~
pip39 install django
pip39 install pysqlite3-binary
~~~

~~~
docker pull nginx
docker run --name nginx -p 8080:80 -d nginx
docker exec -it 9bb78a31a3c5 /bin/bash

https://www.cnblogs.com/carver/articles/16630831.html
安装vim
更换镜像
mv /etc/apt/sources.list /etc/apt/sources.list.bak
更新
apt-get update
apt-get install -y vim

vim /etc/nginx/conf.d/default.conf
location /api {
        proxy_pass http://43.143.162.69:5000; #
        proxy_set_header Host $host;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
    
service nginx restart
    
apt-get update && apt-get install procps
ps -aux


requirements.txt可以通过pip命令自动生成和安装，这种情况更适用于此项目是单独的虚拟python环境
生成requirements.txt文件

pip freeze > requirements.txt
pip3 freeze > requirements.txt
安装requirements.txt依赖

pip install -r requirements.txt
pip3 install -r requirements.txt


sudo yum install python3-devel
yum install libevent-devel

yum install python devel

yum install python-gevent
python3 -m pip install --upgrade pip

pip3 install gevent==1.4.0

from flask import Flask
app = Flask("__name__")

@app.route("/")
def test():
    print("hello flask")
if __name__=="__main__":
  app.run()
~~~

安装vim

~~~
更换镜像
mv /etc/apt/sources.list /etc/apt/sources.list.bak
更新apt-get
apt-get update
下载vim
apt-get install -y vim
下载
apt-get update && apt-get install procps
查看
ps -aux
~~~

### vue部署

~~~
scp -r 本地目录 用户@IP地址:文件路径
~~~

```text
npm run build
```

~~~
scp   dist   root@24234324:/home
docker cp dist ngnix:/usr/nignx/
~~~



~~~
curl -X POST 'https://api.dify.ai/v1/chat-messages' \
--header 'Authorization: Bearer app-keWnLYtmfX2HJ36CsuQQRM4t' \
--header 'Content-Type: application/json' \
--data-raw '{
    "inputs": {"title":"春天"},
    "query": "帮我讲个故事?",
    "response_mode": "streaming",
    "conversation_id": "Ya1JTzghR5YvOT4l",
    "user": "abc-123",
    "files": [
      {
        "type": "image",
        "transfer_method": "remote_url",
        "url": "https://cloud.dify.ai/logo/logo-site.png"
      }
    ]
}'


curl -X GET 'https://api.dify.ai/v1/conversations?user=abc-123&last_id=&limit=20'\
--header 'Authorization: Bearer app-keWnLYtmfX2HJ36CsuQQRM4t'

Copy
Copied!

~~~

