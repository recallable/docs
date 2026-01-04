订单半小时没支付订单处理

~~~
商品加入购物车，生成订单，一定的时间内没支付，占用库存，影响销量。半小时末支付订单处理

~~~

实现流程（性能差）

~~~
1.生成订单，写入订单表，添加时间
2.celery写一个定时任务，每分钟执行一次，查询mysql，现在》添加时间+半小时
3.过期恢复库存，把订单转移到另外的表，订单历史表（恢复场景使用），如果没有应用场景也不统计就删除

库存（库存-支付数量）、锁定库存（生成订单，添加锁定库存）
100   0
100   10  生成订单
90    0   支付成功后

~~~

celery延时任务

~~~python
1.生成订单，写入订单表。。。
2.在tasks.py中添加一个任务，处理没支付订单
def orders_cancle(order):
    #查询数据库
    #查询队列
    alllist = r.lrange('orderlist',0,-1)
    if order in alllist:
        #没支付
    #
2.在生成订单的接口中加一个延时任务小时


from base.tasks import orders_cancle
class OrdersView(APIView):
    def get(self,request):
        orderno='10010'
        #把订单号入到redis队列中  
        #list.push("orderlist",orderno)
        #写入订单表，判断库存，事务
        from datetime import datetime, timedelta
        eta = datetime.utcnow() + timedelta(seconds=10)
        result =orders_cancle.apply_async(args=[orderno], eta=eta)
        print(f"Delayed Task ID: {result.task_id}")
        
        
 在支付成功后的回调接口中把orderno删除 

class  PayCallback():
  
     def get(self,request):
      #获取参数
      #判断是否支付成功，如果成功
      r.lrem("orderlist",orderno)

~~~

延时task中添加以下代码

~~~python
@shared_task
def orders_cancle(orderno):
    print("订单号为"+str(orderno))
    #查询mysql数据库订单状态，如果已经支付不处理，如果没支付，把订单状态改成取消状态（把订单移到取消订单表）


~~~

views中调用

~~~python
from base.tasks import orders_cancle
class OrdersView(APIView):
    def get(self,request):
        orderno='10010'
        r.set_str(orderno,'1')
        from datetime import datetime, timedelta
        eta = datetime.utcnow() + timedelta(seconds=10)
        result =orders_cancle.apply_async(args=[orderno], eta=eta)
        print(f"Delayed Task ID: {result.task_id}")
        
        
class PaySuccess():
    def get(self,request):
         #订单号
         #验证签名
         #r.delete(orderno)
~~~

 ~~~
订单正常生成：
并发访问，同一时刻生成订单，mysql性能差
redis list   lpush  rpop左进右出，先先出出，ask防止任务丢失  lrange  lrem删除

rabbimq消息中间件
 ~~~

下面将详细介绍如何使用 RabbitMQ 实现并发访问订单的异步处理，并结合 Django 的 APIView 来实现。我们的整体思路是：当客户端发起订单请求时，Django 的 APIView 接收请求并将订单信息发送到 RabbitMQ 队列，然后由消费者异步处理订单，这样可以提高系统的并发处理能力。

RabbitMQ 是一个开源的消息代理软件，它实现了高级消息队列协议（AMQP），用于在不同应用程序之间进行异步通信。其核心原理基于生产者 - 消费者模型，主要组件包括生产者、消费者、交换机、队列和绑定。以下是其工作原理的详细流程：

1. **生产者（Producer）**：负责创建消息并将其发送到 RabbitMQ 服务器。生产者并不直接将消息发送到队列，而是将消息发送到交换机。
2. **交换机（Exchange）**：接收生产者发送的消息，并根据路由规则将消息路由到一个或多个队列。交换机有不同的类型，每种类型有不同的路由算法。
3. **队列（Queue）**：是消息的存储缓冲区，用于存储交换机路由过来的消息。队列可以有多个消费者订阅，消息会按照先进先出（FIFO）的原则进行处理。
4. **绑定（Binding）**：定义了交换机和队列之间的关联关系。通过绑定键（Binding Key），交换机可以根据消息的路由键（Routing Key）将消息路由到指定的队列。
5. **消费者（Consumer）**：从队列中获取消息并进行处理。消费者可以监听一个或多个队列，当队列中有新消息时，会自动接收并处理。

### RabbitMQ 的五种机制

#### 1. 消息确认机制（Message Acknowledgment）

- **原理**：为了确保消息不丢失，RabbitMQ 提供了消息确认机制。当消费者接收到消息后，需要向 RabbitMQ 服务器发送一个确认信号（ACK），表示消息已经成功处理。如果消费者在处理消息过程中发生故障，没有发送确认信号，RabbitMQ 会将该消息重新发送给其他消费者。
- **实现方式**：在消费者代码中，可以通过设置 `auto_ack=False` 来手动确认消息。例如，在 Python 的 `pika` 库中：

```python
import pika

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()

channel.queue_declare(queue='hello')

def callback(ch, method, properties, body):
    print(" [x] Received %r" % body)
    # 手动确认消息
    ch.basic_ack(delivery_tag=method.delivery_tag)

channel.basic_consume(queue='hello', on_message_callback=callback, auto_ack=False)

print(' [*] Waiting for messages. To exit press CTRL+C')
channel.start_consuming()
```

#### 2. 消息持久化机制（Message Durability）

- **原理**：为了防止 RabbitMQ 服务器在重启或崩溃时丢失消息，RabbitMQ 支持消息持久化。消息持久化包括交换机持久化、队列持久化和消息持久化。当交换机和队列被声明为持久化时，它们会在服务器重启后仍然存在；当消息被标记为持久化时，它会被写入磁盘，而不是仅仅存储在内存中。
- **实现方式**：在声明交换机和队列时，设置 `durable=True`；在发送消息时，设置 `properties=pika.BasicProperties(delivery_mode=2)` 来标记消息为持久化。例如：

```python
import pika

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()

# 声明持久化交换机
channel.exchange_declare(exchange='direct_logs', exchange_type='direct', durable=True)

# 声明持久化队列
channel.queue_declare(queue='task_queue', durable=True)

message = 'Hello, World!'
# 发送持久化消息
channel.basic_publish(exchange='',
                      routing_key='task_queue',
                      body=message,
                      properties=pika.BasicProperties(
                          delivery_mode=2,  # 使消息持久化
                      ))
print(" [x] Sent %r" % message)
connection.close()
```

#### 3. 交换机机制（Exchange Mechanism）

- 原理

  ：交换机是 RabbitMQ 实现消息路由的核心组件。它接收生产者发送的消息，并根据不同的路由规则将消息路由到一个或多个队列。RabbitMQ 提供了四种主要类型的交换机：

  - **直连交换机（Direct Exchange）**：根据消息的路由键和绑定键的精确匹配来路由消息。
  - **扇形交换机（Fanout Exchange）**：将接收到的消息广播到所有绑定的队列，不考虑路由键。
  - **主题交换机（Topic Exchange）**：根据消息的路由键和绑定键的模式匹配来路由消息。绑定键可以使用通配符 `*`（匹配一个单词）和 `#`（匹配零个或多个单词）。
  - **头交换机（Headers Exchange）**：根据消息的头部信息和绑定的头部参数进行匹配来路由消息，而不是路由键。

- **实现方式**：以下是一个使用扇形交换机的示例：

```python
# 生产者代码
import pika

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()

# 声明扇形交换机
channel.exchange_declare(exchange='logs', exchange_type='fanout')

message = 'Hello, everyone!'
channel.basic_publish(exchange='logs', routing_key='', body=message)
print(" [x] Sent %r" % message)
connection.close()

# 消费者代码
import pika

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()

# 声明扇形交换机
channel.exchange_declare(exchange='logs', exchange_type='fanout')

# 创建一个临时队列
result = channel.queue_declare(queue='', exclusive=True)
queue_name = result.method.queue

# 将队列绑定到交换机
channel.queue_bind(exchange='logs', queue=queue_name)

def callback(ch, method, properties, body):
    print(" [x] Received %r" % body)

channel.basic_consume(queue=queue_name, on_message_callback=callback, auto_ack=True)

print(' [*] Waiting for messages. To exit press CTRL+C')
channel.start_consuming()
```

#### 4. 死信队列机制（Dead Letter Queue）

- 原理

  ：死信队列用于处理无法被正常消费的消息。当消息满足以下条件时，会被发送到死信队列：

  - 消息被拒绝（`basic.reject` 或 `basic.nack`）且 `requeue=False`。
  - 消息过期（TTL，Time To Live）。
  - 队列达到最大长度。

- **实现方式**：在声明队列时，通过设置 `x-dead-letter-exchange` 参数指定死信交换机，通过 `x-dead-letter-routing-key` 参数指定死信路由键。例如：

```python
import pika

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()

# 声明死信交换机
channel.exchange_declare(exchange='dlx_exchange', exchange_type='direct')

# 声明普通队列，并指定死信交换机和死信路由键
args = {
    'x-dead-letter-exchange': 'dlx_exchange',
    'x-dead-letter-routing-key': 'dlx_key'
}
channel.queue_declare(queue='normal_queue', arguments=args)

# 声明死信队列
channel.queue_declare(queue='dlx_queue')
channel.queue_bind(exchange='dlx_exchange', queue='dlx_queue', routing_key='dlx_key')

# 发送消息到普通队列
message = 'This is a test message.'
channel.basic_publish(exchange='', routing_key='normal_queue', body=message)
print(" [x] Sent %r" % message)

connection.close()
```

#### 5. 延迟队列机制（Delayed Queue）

- **原理**：延迟队列用于实现消息的延迟处理。RabbitMQ 本身并没有直接支持延迟队列，但可以通过消息过期和死信队列的组合来实现。当消息设置了过期时间，在过期后会被发送到死信队列，消费者从死信队列中获取消息进行处理，从而实现延迟处理的效果。
- **实现方式**：以下是一个简单的延迟队列实现示例：

```python
import pika
import time

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()

# 声明死信交换机
channel.exchange_declare(exchange='dlx_exchange', exchange_type='direct')

# 声明延迟队列，并指定死信交换机和死信路由键
args = {
    'x-dead-letter-exchange': 'dlx_exchange',
    'x-dead-letter-routing-key': 'dlx_key',
    'x-message-ttl': 5000  # 消息过期时间为 5 秒
}
channel.queue_declare(queue='delay_queue', arguments=args)

# 声明死信队列
channel.queue_declare(queue='dlx_queue')
channel.queue_bind(exchange='dlx_exchange', queue='dlx_queue', routing_key='dlx_key')

# 发送消息到延迟队列
message = 'This is a delayed message.'
channel.basic_publish(exchange='', routing_key='delay_queue', body=message)
print(" [x] Sent %r" % message)

# 消费者从死信队列接收消息
def callback(ch, method, properties, body):
    print(" [x] Received delayed message: %r" % body)

channel.basic_consume(queue='dlx_queue', on_message_callback=callback, auto_ack=True)

print(' [*] Waiting for delayed messages. To exit press CTRL+C')
channel.start_consuming()
```

docker 在centos下部署RabbitMQ

在 CentOS 系统下使用 Docker 部署 RabbitMQ 是一种高效且便捷的方式，下面将详细介绍具体的部署步骤。

### 1. 安装 Docker

若你的 CentOS 系统尚未安装 Docker，可按以下步骤进行安装：

```bash
# 更新系统包
sudo yum update -y

# 安装必要的依赖包
sudo yum install -y yum-utils device-mapper-persistent-data lvm2

# 添加 Docker 官方镜像源
sudo yum-config-manager --add-repo https://download.docker.com/linux/centos/docker-ce.repo

# 安装 Docker CE
sudo yum install -y docker-ce docker-ce-cli containerd.io

# 启动 Docker 服务并设置开机自启
sudo systemctl start docker
sudo systemctl enable docker
```

### 2. 拉取 RabbitMQ 镜像

可以从 Docker Hub 拉取 RabbitMQ 官方镜像，为了使用管理界面，推荐拉取带有 `management` 标签的镜像：

```bash
docker pull rabbitmq:3.12-management
```

这里的 `3.12` 是版本号，你可按需选择合适的版本。

### 3. 创建并运行 RabbitMQ 容器

```bash
docker run -d \
  --name rabbitmq \
  -p 5672:5672 \
  -p 15672:15672 \
  -e RABBITMQ_DEFAULT_USER=admin \
  -e RABBITMQ_DEFAULT_PASS=admin \
  rabbitmq:3.12-management
```

~~~
docker ps
~~~



参数说明：

- `-d`：以守护进程模式运行容器。
- `--name rabbitmq`：为容器指定名称为 `rabbitmq`。
- `-p 5672:5672`：将容器内的 5672 端口映射到宿主机的 5672 端口，5672 是 RabbitMQ 的 AMQP 协议默认端口。
- `-p 15672:15672`：将容器内的 15672 端口映射到宿主机的 15672 端口，15672 是 RabbitMQ 管理界面的默认端口。
- `-e RABBITMQ_DEFAULT_USER=admin`：设置 RabbitMQ 的默认用户名。
- `-e RABBITMQ_DEFAULT_PASS=admin`：设置 RabbitMQ 的默认密码。

### 4. 验证 RabbitMQ 是否正常运行

```bash
# 查看容器运行状态
sudo docker ps

# 查看 RabbitMQ 日志
sudo docker logs rabbitmq
```



若容器状态为 `Up` 且日志中无明显错误信息，则表明 RabbitMQ 已成功启动。

### 5. 访问 RabbitMQ 管理界面

打开浏览器，访问 `http://<your_server_ip>:15672`，使用之前设置的用户名（`admin`）和密码（`admin`）登录管理界面。若能成功登录，说明 RabbitMQ 已正常部署并可使用。

### 6. 停止和删除容器（可选）

若需要停止或删除 RabbitMQ 容器，可执行以下命令：

```bash
# 停止容器
sudo docker stop rabbitmq

# 删除容器
sudo docker rm rabbitmq
```

### 7. 持久化数据（可选）

若要持久化 RabbitMQ 的数据，可在运行容器时挂载数据卷：

```bash
sudo docker run -d --name rabbitmq -p 5672:5672 -p 15672:15672 \
  -e RABBITMQ_DEFAULT_USER=admin \
  -e RABBITMQ_DEFAULT_PASS=admin \
  -v /your/local/data:/var/lib/rabbitmq \
  rabbitmq:3.12-management
```

这里的 `/your/local/data` 是宿主机上用于存储 RabbitMQ 数据的目录。

这些机制使得 RabbitMQ 成为一个强大、可靠的消息队列系统，能够满足不同场景下的异步通信需求。

### 1. 环境准备

首先，确保你已经安装了以下组件：

- Django：用于构建 Web 应用。
- RabbitMQ：消息队列服务。
- `pika`：Python 的 RabbitMQ 客户端库。

可以使用以下命令安装所需的 Python 库：

```bash
pip install  pika
```

在 `order_app/views.py` 中编写一个 APIView 来接收订单请求，并将订单信息发送到 RabbitMQ 队列：

```python
import pika
from django.http import JsonResponse
from rest_framework.views import APIView

class OrderCreateView(APIView):
    def post(self, request):
        # 假设订单信息在请求的 JSON 数据中
        order_data = request.data
        #获取userid
        #查询购物车
        #生成订单号
        #orders = {"orderno":1323432,'money':100}

        try:
            # 连接到 RabbitMQ 服务器
            connection = pika.BlockingConnection(
                pika.ConnectionParameters(
                    host='47.122.18.138',  # 仅主机名或IP，不要协议前缀
                    port=5672,               # AMQP协议端口，不是管理界面端口
                    credentials=pika.PlainCredentials('admin', 'admin')  # 替换为实际用户名和密码
                )
            )
            channel = connection.channel()

            # 声明一个队列
            channel.queue_declare(queue='order_queue')

            # 发送订单信息到队列
            channel.basic_publish(exchange='',
                                  routing_key='order_queue',
                                  body=str(order_data))

            # 关闭连接
            connection.close()

            return JsonResponse({'message': '订单请求已接收，正在处理中'}, status=200)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
```

### 5. 配置 URL

在 `order_app/urls.py` 中配置 URL：

```python
from django.urls import path
from .views import OrderCreateView

urlpatterns = [
    path('create-order/', OrderCreateView.as_view(), name='create-order'),
]
```

然后在 `order_project/urls.py` 中包含 `order_app` 的 URL：

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('order_app.urls')),
]
```

### 6. 编写 RabbitMQ 消费者

创建一个新的 Python 文件，例如 `order_consumer.py`，用于从 RabbitMQ 队列中接收订单信息并进行处理：

```python
import pika

def process_order(ch, method, properties, body):
    # 模拟订单处理逻辑
    order_data = eval(body.decode())
    print(f"正在处理订单: {order_data}")
    # 这里可以添加实际的订单处理代码，如保存到数据库等

# 连接到 RabbitMQ 服务器
# 正确的连接方式
connection = pika.BlockingConnection(
    pika.ConnectionParameters(
        host='101.201.225.207',  # 仅主机名或IP，不要协议前缀
        port=5672,               # AMQP协议端口，不是管理界面端口
        credentials=pika.PlainCredentials('admin', 'admin')  # 替换为实际用户名和密码
    )
)

channel = connection.channel()

# 声明一个队列
channel.queue_declare(queue='order_queue')

# 消费消息
channel.basic_consume(queue='order_queue',
                      on_message_callback=process_order,
                      auto_ack=True)

print('等待订单消息...')
channel.start_consuming()
```

### 7. 运行项目和消费者

- 启动 RabbitMQ 消费者：

```bash
python order_consumer.py
```

Fastapi  views.py中

~~~python
import pika
@user_router.get("/addmq")
async def addmq(taskid:int):
    connection = pika.BlockingConnection(
                pika.ConnectionParameters(
                    host='47.122.18.138',  # 仅主机名或IP，不要协议前缀
                    port=5672,               # AMQP协议端口，不是管理界面端口
                    credentials=pika.PlainCredentials('admin', 'admin')  # 替换为实际用户名和密码
                )
            )
    channel = connection.channel()

    # 声明一个队列
    channel.queue_declare(queue='oatask')

    # 发送订单信息到队列
    channel.basic_publish(exchange='',
                            routing_key='oatask',
                            body=str(taskid))

    # 关闭连接
    connection.close()
        
    return {"code":200}


# RabbitMQ 消费者处理函数
def process_order(ch, method, properties, body):
    """处理来自 RabbitMQ 的消息"""
    try:
        # 解析消息内容
        task_data = json.loads(body.decode())
        task_id = task_data.get('task_id') if isinstance(task_data, dict) else int(body.decode())
        
        print(f"正在处理审批任务: {task_id}")
        
        # 在这里添加实际的任务处理逻辑
        # 例如：调用审批函数、更新数据库等
        # audittask(task_id)  # 调用审批函数
        # 模拟处理过程
        print(f"任务 {task_id} 处理完成")
        
    except Exception as e:
        print(f"处理任务时出错: {str(e)}")
        # 可以将错误的任务重新入队或记录到错误日志


# RabbitMQ 消费者线程
def start_rabbitmq_consumer():
    """启动 RabbitMQ 消费者"""
    try:
        # 连接到 RabbitMQ 服务器
        connection = pika.BlockingConnection(
            pika.ConnectionParameters(
                host='47.122.18.138',  # 仅主机名或IP，不要协议前缀
                port=5672,               # AMQP协议端口，不是管理界面端口
                credentials=pika.PlainCredentials('admin', 'admin'),  # 替换为实际用户名和密码
                heartbeat=600,  # 心跳检测
                blocked_connection_timeout=300
            )
        )
        
        channel = connection.channel()

        # 声明一个队列
        channel.queue_declare(queue='oatask', durable=False)

        # 设置消费者
        channel.basic_qos(prefetch_count=1)  # 每次只处理一个消息
        channel.basic_consume(queue='oatask',
                              on_message_callback=process_order,
                              auto_ack=True)  # 自动确认消息

        print('等待审批任务消息...')
        channel.start_consuming()
        
    except Exception as e:
        print(f"RabbitMQ 消费者启动失败: {str(e)}")

import threading
# 启动 RabbitMQ 消费者（在应用启动时调用）
def init_rabbitmq_consumer():
    """初始化 RabbitMQ 消费者"""
    # 在单独的线程中启动消费者
    consumer_thread = threading.Thread(target=start_rabbitmq_consumer, daemon=True)
    consumer_thread.start()
    print("RabbitMQ 消费者已启动")
    
~~~

Main.py

~~~python
@app.on_event("startup")
async def startup_event():
    init_rabbitmq_consumer()
~~~

