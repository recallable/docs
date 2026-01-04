### 1.websocket介绍

~~~
图片上传，qps限制，存入redis  list中，aps定时任务设置每秒执行一次，每次查询10个调用 

def idcard():
   img = 
   r.rpush('imglist',img)
   return {"code":200,"mes":""}
   
   
def find(img):
		data =r.get(img)
		if r.get(img):
		   return {"code":200,'data':data}
      
   
   
aps

def task():
    r.lrange()
    mes = bdapi.idcard()
    r.set(i,json.dumps(mes))
    
  
  
  
两种方式
1.在定时任务中识别完存入redis,vue   
axios.post('idcard',).then(res=>{
   var t = setInterval(()=>{
     axios.get('find?img').then(res=>{
     	if (res.data.code == 200){
     			name.value=res.data.name
     			clearInterval(t)
     	}
     
     })
   
   },1000)
			
})
~~~



~~~
首页展示
问答：一问一答

http
https

sse 流式响应
单工协议，客户向服务发起请求，服务处理响应返回，sse相对于http流式响应，接收信息响应

websocket全双工通讯协议，相当建立了一个通道，客户向服务发起请求，服务以唯一的标识为key,conn为value存储
服务主动向客户推送消息。服务500，客户出现问题，主动调用close方法。时时业务的处理

全双工通讯协议,ws或者wss协议
原来的web中：

http协议： 无状态 & 短连接

客户端主动连接服务端。

客户端向服务端发送消息，服务端接收后，返回数据

客户端接收到数据

断开连接

https协议 = http协议 + 对数据进行加密

我们在开发过程中，想要保留一些状态信息，基于Cookie来做

现在支持：

http协议：一次请求一次响应

websocket协议： 创建持有的连接不断开，基于这个连接可以进行收发数据。【服务端向客户端主动推送消息】

web聊天室

实时图标，柱状图、饼图（echarts）


~~~

http协议-》连接-》数据传输-》断开连接

websocket 协议 （ws://或者wss://）→ 建立在 http 协议之上

连接， 客户端发出请求握手（验证）， 客户端发送一段消息，后端接收到消息后，做一些特殊处理并返回。服务端支持 websocket 协议

WebSocket协议是基于TCP的一种新的协议。WebSocket最初在HTML5规范中被引用为TCP连接，作为基于TCP的套接字API的占位符。它实现了浏览器与服务器全双工(full-duplex)通信。其本质是保持TCP连接，在浏览器和服务端通过Socket进行通信。

客户端向服务端发送握手信息

~~~
GET /chatsocket HTTP/1.1
Host: 127.0.0.1:8002
Connection: Upgrade
Pragma: no-cache
Cache-Control: no-cache
Upgrade: websocket
Origin: http://localhost:63342
Sec-WebSocket-Version: 13
Sec-WebSocket-Key: mnwFxiOlctXFN/DeMt1Amg==
Sec-WebSocket-Extensions: permessage-deflate; client_max_window_bits
~~~

服务端接收
接收后的加密过程

~~~
// Sec-WebSocket-Key 与 magic String 进行拼接
Sec-WebSocket-Key: mnwFxiOlctXFN/DeMt1Amg==  
magic_string = '258EAFA5-E914-47DA-95CA-C5AB0DC85B11'
v1 = "mnwFxiOlctXFN/DeMt1Amg==" +  '258EAFA5-E914-47DA-95CA-C5AB0DC85B11'

v2 = hmac1(v1)  // 通过 hmac1 进行加密
v3 = base64(v2) // 通过 base64 加密

~~~

返回数据

~~~
HTTP/1.1 101 Switching Protocols
Upgrade:websocket
Connection: Upgrade
Sec-WebSocket-Accept: 密文
~~~


收发数据（加密）

先获取第 2 个字节，对应 8 位

在获取第二个字节的后 7 位

断开连接ncey

websocket

~~~
websocket是一种全双工通讯协议，基于ws和wss协议。持久化链接，适当处理时时业务，比如聊天系统，大屏可视化，消息推送，基于tcp实现,对socket进行的封装,客户端和服务端
onopen建立链接
onmessage接收消息
send发送消息
onclose关闭
~~~

实名认证

~~~
定时任务中调用百度api获取到用户信息推送给客户
1.fastapi中配制websocket服务允许 wsdict={“userid”:connection}
2.在定时任务中获取消息
   wsdict[userid].send({"name":'','code':'','address':''})
   
vue
1.  var ws = new Websocket("ws://localhost:8000/123")
ws.onmessage=(event)=>{
event.data

}
~~~





### 2.应用场景

### 1.消息推送、基金、股票、监控（农业、服务器）、聊天系统、服务器监测

消息推送

~~~
celery调用百度api图片识别，获取到信息推送给页面
~~~

农业系统

需求：

10个，每个里面有温度传感器，获取当前温度和数据库值对比，如果超出范围，空调接口调整温度。获取湿度，如果超出范围通过（语音播报）

```
连接温度传感器，获取接口获取温度，45  数据库限1号  20  30，连接调用空调，调用接口-25
定时任务2天执行一次，连接摄像头，拍照片，获取图片流，把图片流调用百度ORC识别虫子，害连接农药设备，调用


1  草莓
2  苹果

创建一张表  大棚信息
id  编号  种植名称  最低温度  最高温度   
1   1001   草莓       10        30

设备表
id  大鹏编号        ip地址        端口号      类型
     1001          /number      3310        1
     1001       /number       3310        2
     1003       /number       3310        1
     1004       /number       3310        1
```

实现流程

~~~
1.用flask写一个接口  生成随机数返回
def number():
   return {"number":random.randint(10,100)}

1.创建 vue页面，导入echarts图表库
2.写一个接口，获取所有的大棚信息，requests.get("flask 接口")，
xdata=[]
ydata=[]
读取大棚信息
for i in res:
    xdata.append(i.name)
    data = requests.get("flask 接口")
    ydata.append(data['number'])

3.页面渲染
~~~

代码

~~~
1.Vue页面列表
2.用flask写四个接口，模块温度、湿度、空调、洒水装备

from flask import Flask,jsonify
import random

app=Flask(__name__)

@app.route('/wendu')
def wendu():
    return jsonify({"code":200,'wendu':random.randint(15,30)})

if __name__ == '__main__':
    app.run()

3.用django写一个接口
data = 大鹏.objects.all()
namelist =[]
errormes=''

while true:
  sleep(1)
  for i in data:
    dict ={"name":i.name}
    device = i.device.all()
    for j in device:
       if j.types  ==1:
          mes = requests.get("http://localhost:5000/wendu")
          dict['wendu']=mes['wendu']
          if mes['wendu']>i.max or mes['wendu']<min:
              errormes+=i.name +"目前的温度是"+mes['wendu']+"有异常需要处理"
               tmes = requests.post("http://localhost:5000/kt",data={"number":-5})
   #通过websocket每秒向Vue主动推荐一次数据   
               
  return Response({"code":200,'namelist':namelist,'errormes':errormes})      
            
     
~~~

聊天业务 ，用户和客服聊天

```
vue页面 开始咨询
用户点击开始咨询建立一个websocket连接，Vue new websocket，携带当前用户的id，服务端接收建立连接。以用户id创建一个组，{"user1001":"conn"}
客户端向服务端发送消息，服务端根据userid找到链接进行操作
```

服务器监测

公司有10台服务器，大屏可视化。提供10台服务器的基本信息，csv或者excel批量导入。时时监听服务器上cpu（70%）占用率和硬盘空间（80%），在vue页面显示有异常的数据用图表显示

![image-20250827100541660](/Users/hanxiaobai/Library/Application Support/typora-user-images/image-20250827100541660.png)

1.创建一张表，字段为：  id  服务器名   服务器ip地址  端口号  用户名   密码    cpu    硬盘空间  邮箱地址（csv数据导入，pandas）

2.创建一张监控表

服务id  类型(cpu,空间)     数据

1                1                      80

1               2                      75

2.写一个接口，读取监测表信息，遍历通过 服务器ip地址  端口号  用户名   密码 paramiko模块进行连接，用exec_command获取服务器cpu占用率，50%和数据中预警值对比

实现流程

~~~
1.创建三张表，服务器表，命令表，服务器命令表，
2.通过一个文件上传的Vue页面，点击上传用pandas导入文件，写入服务器表
3.直接在命令表和服务器命令表添加测试数据
4.celery配制一个定时任务，每分钟执行一次
    读取服务器信息
    用paramikio模块连接服务器，获取磁盘占用率，大于20报警
5.通过websocket推送到vue显示
~~~



### Paramiko介绍

Paramiko 是 Python 中用于实现 SSH（Secure Shell）协议的第三方库，它允许开发者通过编程方式与远程服务器（SSH）服务器进行交互，实现远程命令执行、文件传输（SFTP/SCP）等功能。其名称来源于 "Paramiko" = "Paranoid"（偏执的） + "SSH"，寓意着它专注于安全的 SSH 通信。

核心功能

1. **SSH 远程连接**
   支持通过密码或密钥（RSA、DSA 等）认证方式连接远程服务器，兼容 SSHv2 协议。
2. **远程命令执行**
   可以在远程服务器上执行单条命令或批量命令，并获取命令输出结果（stdout）和错误信息（stderr）。
3. **文件传输**
   集成 SFTP（SSH File Transfer Protocol）功能，支持上传、下载文件，以及创建、删除远程目录等文件操作。
4. **端口转发**
   支持本地端口转发、远程端口转发和动态端口转发，实现类似 `ssh -L` 或 `ssh -R` 的功能。

主要应用场景

- 自动化运维：批量管理远程服务器（如部署代码、执行脚本、监控状态）。
- 远程文件同步：通过 SFTP/SCP 自动上传或下载数据。

案例代码

~~~python
import paramiko

def get_host(host,port,name,password,comm):
  client = paramiko.SSHClient()
  # 自动接受未知的主机密钥
  client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
  # 连接服务器
  client.connect(
      hostname=host,
      port=port,
      username=name,
      password=password,
      timeout=15,
      allow_agent=False,
      look_for_keys=False
  )
  command=comm
  stdin, stdout, stderr = client.exec_command(command, timeout=timeout)   
  # 读取输出（注意：对于长输出需要循环读取）
  stdout_str = stdout.read().decode('utf-8', errors='replace').strip()

  print(stdout_str)
	return stdout_str

~~~

~~~
每小时10台linux服务器的cpu占用情况

mysql
id  name         ip                       port    username  password
1   A服务器       192.168.1.1               22       root      123r@asdf
1   B服务器       192.168.1.2               22

xdata=[]
ydata=[]
for i in res:
    xdata.append(i.name)
    data = get_host(i.ip,i.port,i.username,i.password,'top')
    ydata.append(data)

~~~



获取大小超过20G的分区

~~~python
import paramiko
import re

def parse_large_disks(df_output, min_size_gb=200):
    """
    解析df -h的输出，筛选出Size大于指定GB的分区
    
    参数:
        df_output: df -h命令的输出字符串
        min_size_gb: 最小磁盘大小(GB)，默认500
    
    返回:
        符合条件的分区列表
    """
    # 按行分割输出
    lines = df_output.strip().split('\n')
    
    # 跳过标题行
    if not lines:
        return []
    
    header = lines[0]
    result = []
    
    # 正则表达式匹配磁盘大小（如100G, 2.5T等）
    size_pattern = re.compile(r'^(\d+(\.\d+)?)([GTP])$')
    
    for line in lines[1:]:
        # 分割行数据（处理多个空格的情况）
        parts = re.split(r'\s+', line.strip())
        
        # 确保行数据格式正确
        if len(parts) < 4:
            continue
            
        filesystem = parts[0]
        size_str = parts[1]
        used = parts[2]
        avail = parts[3]
        use_percent = parts[4]
        mounted_on = parts[5] if len(parts) > 5 else ''
        
        # 解析大小
        match = size_pattern.match(size_str)
        if not match:
            continue
            
        size_value = float(match.group(1))
        size_unit = match.group(3)
        
        # 转换为GB以便比较
        size_gb = size_value
        if size_unit == 'T':  # 1TB = 1024GB
            size_gb = size_value * 1024
        elif size_unit == 'P':  # 1PB = 1024TB = 1048576GB
            size_gb = size_value * 1024 * 1024
        
        # 筛选出大于指定大小的分区
        if size_gb > min_size_gb:
            result.append({
                'filesystem': filesystem,
                'size': size_str,
                'size_gb': round(size_gb, 2),
                'used': used,
                'avail': avail,
                'use_percent': use_percent,
                'mounted_on': mounted_on
            })
    
    return result


client = paramiko.SSHClient()
# 自动接受未知的主机密钥
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
# 连接服务器
client.connect(
    hostname='47.122.18.138',
    port=22,
    username='root',
    password='123456@abc',
    timeout=15,
    allow_agent=False,
    look_for_keys=False
)
command="df -h"
timeout=30
# print(client)
stdin, stdout, stderr = client.exec_command(command, timeout=timeout)   
# # 读取输出（注意：对于长输出需要循环读取）
stdout_str = stdout.read().decode('utf-8', errors='replace').strip()
# stderr_str = stderr.read().decode('utf-8', errors='replace').strip()

large_disks = parse_large_disks(stdout_str, min_size_gb=20)
            
if large_disks:
    print(f"找到{len(large_disks)}个大小超过20G的分区:")
    for disk in large_disks:
        print(f"- {disk['filesystem']} 大小: {disk['size']} "
                f"已用: {disk['used']} 可用: {disk['avail']} "
                f"挂载点: {disk['mounted_on']}")
else:
    print("没有找到大小超过20G的分区")

~~~

echarts地址：https://echarts.apache.org/zh/index.html

### 从 npm 获取

```text
npm install echarts --save
```

echarts代码

~~~vue
<template>
  <div>

 <div id="main" style="width:500px;height:500px;"></div>
    
  </div>
</template>

<script>
import { onMounted } from 'vue';
import http from '../http'
import * as echarts from 'echarts';

export default {
  setup() {
    onMounted(()=>{
        
        getdatalist()
    
    })
    const xlist=['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
    const ylist=[10, 200, 150, 80, 70, 110, 130]
   
    const inites=()=>{
       

        var chartDom = document.getElementById('main');
        var myChart = echarts.init(chartDom);
        var option;

        option = {
        xAxis: {
            type: 'category',
            data: xlist,
        },
        yAxis: {
            type: 'value'
        },
        series: [
            {
            data: ylist,
            type: 'bar'
            }
        ]
        };

        option && myChart.setOption(option);
    };

    const getdatalist=()=>{
        http.get('').then(res=>{
            xlist = res.data.xlist
            ylist = res.data.ylist
            inites()
        })
    }

    return {
        inites,
        xlist,
        ylist,
        getdatalist
    };
    }
};
</script>
~~~

### 3.使用

由于channels 4.0.0 将daphne组件视为可选项（https://stackoverflow.com/a/76080493/11442415），所以如果要使用最新版，应该额外安装该组件。操作如下：

1. 先升级django、channels、channels-redis至最新版：

   ```shell
   pip install django -U
   
   pip install channels -U
   
   pip install channels-redis -U
   ```

2. 安装daphne组件并升级至最新版：

   ```shell
   pip install daphne -U
   ```

3. 配置settings.py的已安装应用：

   ```python
   INSTALLED_APPS = [
       'daphne',
       'channels',
       'django.contrib.admin',
       ...
   ]
   ```

4. 启动django服务器。

   如果显示：
   **Starting ASGI/Daphne version 4.0.0 development server** at http://127.0.0.1:8000/
   Quit the server with CTRL-BREAK.

   则可以正常使用。

   

   如果显示：
   **Starting development server** at http://127.0.0.1:8000/
   Quit the server with CTRL-BREAK.

   则表示没有安装成功。

1.安装

~~~
django==4.0.5
channels==3.0.5
channels-redis==2.4.2
~~~

2.注册channels

~~~
INSTALLED_APPS = [
	    'django.contrib.admin',
	    'django.contrib.auth',
	    'django.contrib.contenttypes',
	    'django.contrib.sessions',
	    'django.contrib.messages',
	    'django.contrib.staticfiles',
	    'channels',
	    'app01.apps.App01Config'
	]

~~~

3.在 settings.py 中添加 asgi_application，ws_demo项目名

```python
	ASGI_APPLICATION = 'ws_demo.asgi.application'
  CHANNEL_LAYERS = {
    "default": {
        "BACKEND": "channels_redis.core.RedisChannelLayer",
        "CONFIG": {
            "hosts": [("127.0.0.1", 6379)],
        },
    },
}  
```

4.修改asgi.py文件

ASGI 由 Django 团队提出，为了解决在一个网络框架里（如 Django）同时处理 HTTP、HTTP2、WebSocket 协议。为此，Django 团队开发了 Django Channels 插件，为 Django 带来了 ASGI 能力。
 在 ASGI 中，将一个网络请求划分成三个处理层面，最前面的一层，interface server（协议处理服务器），负责对请求协议进行解析，并将不同的协议分发到不同的 Channel（频道）；频道属于第二层，通常可以是一个队列系统。频道绑定了第三层的 Consumer（消费者）。 

~~~python
	import os
	
	from django.core.asgi import get_asgi_application
	from channels.routing import ProtocolTypeRouter, URLRouter
	from ws_demo import routings
	
	os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ws_demo.settings')
	
	# application = get_asgi_application()
	
	# 支持 http 和 WebSocket 请求
	application = ProtocolTypeRouter({
	    "http": get_asgi_application(),  # 自动找 urls.py ， 找视图函数  --》 http
	    "websocket": URLRouter(routings.websocket_urlpatterns),  # routing(urls)、 consumers(views)
	})

~~~

5.在settings.py同级目录下创建routings.py

~~~python
from django.urls import re_path

from app01 import consumers

websocket_urlpatterns = [
    # 示例 url ： xxxxx/room/x1/
    re_path(r"room/(?P<group>\w+)/$", consumers.ChatConsumer.as_asgi())
]

~~~

6.在子应用下创建consumers.py文件

~~~python
from channels.generic.websocket import WebsocketConsumer
from channels.exceptions import StopConsumer

from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer


import json

class ChatConsumer(WebsocketConsumer):  # 继承WebsocketConsumer
#    room_name = 'chat_all_data'
   def websocket_connect(self, message):
        print("有人进行连接了。。。。")
        # cls = ChatConsumer
        # self.room_group_name = cls.room_name
        # print(self.scope['url_route']['kwargs'])
        self.group_name = self.scope['url_route']['kwargs']['group']
        # self.channel_layer.group_add(self.group_name,self.channel_name)
        # self.group_name = "2"
        async_to_sync(self.channel_layer.group_add)(str(self.group_name), self.channel_name)
       
      
       # 有客户端向后端发送 WebSocket 连接的请求时，自动触发(握手)
        self.accept()
       

   def websocket_receive(self, message):
       # 浏览器基于 WebSocket 向后端发送数据，自动触发接收消息
       #消息持久化 mysql  redis
        print(message['text'])
    #     data = json.loads(message['text'])
    #     message = data['message']
    #     room = str(data['from'])
    # #    self.send(message)
    #     channel_layer = get_channel_layer()
      
    #     async_to_sync(channel_layer.group_send)(
    #         room,#房间组名
    #         {
    #             'type':'send_to_chrome', #消费者中处理的函数
    #             'data':message
    #         }
    #     )


       
    

   def websocket_disconnect(self, message):
       # 客户端向服务端断开连接时，自动触发
        print("连接断开！！")
        self.group_name = self.scope['url_route']['kwargs']['group']
        
        
        async_to_sync(self.channel_layer.group_discard)(
            self.group_name,
            self.channel_name
        )
        raise StopConsumer()
    #自定义的处理房间组内的数据
   def send_to_chrome(self, event):
        try:
            data = event.get('data')
            #接收房间组广播数据，将数据发送给websocket
            self.send(json.dumps(data,ensure_ascii=False))
        except Exception as e:
            pass



~~~

7.vue调用

~~~vue
<template>
<div>
<div id="main" style="width:200px;height:300px;"></div>

 <el-row>
    <el-col :span="10"><div class="grid-content ep-bg-purple-dark" />
    <ul>
   
   {{data}}
    </ul>
    </el-col>
  
 </el-row>

  
  
</div>
</template>

<script lang="ts" setup>
import {ref,onMounted}  from 'vue'





//搜索用的
const socket = ref(null)
const data = ref()





const initwesockt=()=>{
    socket.value = new WebSocket("ws://localhost:8000/room/1/");

    // 当客户端和服务端刚创建好连接(self.accept)之后，自动触发.
    socket.value.onopen =  (event)=>{
        console.log("连接成功")
    }

    // 回调函数，客户端接收服务端消息
    socket.value.onmessage =  (event)=>{
    
        data.value=event.data
        //data {"name":'zs',"id":1}
       
        //mlist.value.push(data)
    }

    // // 当断开连接时，触发该函数
    // this.socket.onclose =function (event){
    // let tag = document.createElement("div");
    // tag.innerText = "[连接断开]";
    // document.getElementById("message").appendChild(tag);
    // }


}

onMounted(()=>{
    initwesockt()
})
</script>



~~~

### 推送视图

~~~python
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
import random

class TestWebsocket(APIView):
    def get(self,request): 
        #获取信息
        #查询数据库对比
        
        # update = AllDataConsumersUpdate()
        # update.all_active_visit_data()
        channel_layer = get_channel_layer()
        send_data = {"error":"1号大鹏温度太高",'namelist':['1001','1002'],'valuelist':[random.randint(10,100),random.randint(100,200)]}
        # send_data = {"name":rand.randint(1,100)}
        async_to_sync(channel_layer.group_send)(
            '1',#房间组名
            {
                'type':'send_to_chrome', #消费者中处理的函数
                'data':send_data
            }
        )
        return JsonResponse({"code":200,"msg":"更新数据成功"})
~~~

聊天案例

~~~

单聊
群聊
~~~

客服系统-》在线咨询

~~~
3个客服

客服建议连接
kefu1 顶起奇才       kefu1  连接
kefu2 2222才       kefu2  连接

kefulist=[4,15,8]

500个用户

userid  1  张三        1 连接
userid  2  小明        2  连接 

分配客服 
kefu4   1，4，7
15  2，5，8
8   3，6，9

{"type":1,“from”:'1','to':'1','message':["你在吗，多少钱",'我的电话是苛要要']

~~~

~~~
websocket
消息推送
上传图片到云服务器-》获取url->向接口发起请求，传递url-》接口将url加入队列，返回-》建立websocket/图片url

celery开启定时任务
获取数据 lrange('',0,2)

在线客服
多个客服
kefulist = [1,2,8]
多个用户
10,11,12

hash()%5
~~~

### 协程使用

~~~python
# from __future__ import absolute_import, unicode_literals
import json

import logging

logging.basicConfig(level=logging.DEBUG)

from asgiref.sync import async_to_sync
from celery import Celery, shared_task
from channels.layers import get_channel_layer
from rusers.consumers import ImageConsumer
import time
from celery import Celery
from aiohttp import ClientSession
import asyncio

from utils import redis

from utils.common import get_bdaccess_token

app = Celery('xhsapi')
app.config_from_object('django.conf:settings', namespace='CELERY')

@shared_task
def process_urls():
    # loop = asyncio.get_event_loop()
    print("定时任务1————————————————————————————————")
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loop.run_until_complete(process_urls_coroutine())

async def process_urls_coroutine():
    # 从Redis列表中获取两个URL
    urls = redis.lgetall('idcardimg', 0, 1)

    # 使用协程并发请求
    async with ClientSession() as session:
        tasks = [process_url(session, url) for url in urls]
        await asyncio.gather(*tasks)

async def process_url(session, url):
    # 发送请求到百度身份证识别接口
    print('++++++++++++++执行定时任务+++++++++')
    try:
        url1 = url.decode().split('userid:')[0]
        userid = url.decode().split('userid:')[1]

        # 身份证识别
        # bdurl = "https://aip.baidubce.com/rest/2.0/ocr/v1/idcard?access_token=" + get_bdaccess_token()
        # payload = 'id_card_side=front&url=' + url1 + '&detect_risk=false&detect_quality=false&detect_photo=false&detect_card=false&detect_direction=false'
        # headers = {
        #     'Content-Type': 'application/x-www-form-urlencoded',
        #     'Accept': 'application/json'
        # }

        # 普通文字识别接口
        bdurl = "https://aip.baidubce.com/rest/2.0/ocr/v1/general_basic?access_token=" + get_bdaccess_token()
        payload = 'url=' + url1 + '&detect_direction=false&detect_language=false&paragraph=false&probability=false'
        headers = {
            'Content-Type': 'application/x-www-form-urlencoded',
            'Accept': 'application/json'
        }

        async with session.post(bdurl, headers=headers, data=payload) as response:
            if response.status == 200:
                data = await response.json()
                print(data)
                channel_layer = get_channel_layer()
                await channel_layer.group_send(
                    f"user_{userid}",
                    {
                        'type': 'send_result',
                        'result': data,
                    }
                )

                redis.lrem('idcardimg', 0, url)
    except Exception as e:
        # 处理请求失败的情况
        print(f"Error processing URL {url}: {e}")
    print('++++++++++++++结束定时任务+++++++++')
~~~

echarts时时显示

接口

~~~python
class TestWebsocketAPI(APIView):
    def get(self,request):
        n1 = request.GET.get("n1")
        n2 = request.GET.get("n2")
        n3 = request.GET.get("n3")
        nlist = [n1,n2,n3]
        
        channel_layer = get_channel_layer()
        async_to_sync(channel_layer.group_send)(
            'home',#房间组名
            {
                'type':'send_to_chrome', #消费者中处理的函数
                'data':nlist
            }
        )
        return JsonResponse({"code":200,"msg":"更新数据成功"})
~~~

vue

~~~vue
<template>
  <div>
  <div id="main" style="width:500px;height:300px;"></div>
   请输入问题<el-input v-model="mes"></el-input>
  <el-button @click="submit">提交</el-button>
  {{answer}} 

  </div>
</template>

<script lang="ts" setup>  
import { ref,onMounted } from 'vue'  
import http from "../http";  
import * as echarts from 'echarts';


const orderlist = ref([1001,1002,1003])
const countlist = ref([100,200,50])
const websocket =ref()

const initwebsocket=()=>{
    websocket.value = new WebSocket("ws://localhost:8000/room/home/");
    websocket.value.onopen =  (event)=>{
        alert('连接成功')
    }
    websocket.value.onmessage =  (event)=>{
        console.log(JSON.parse(event.data))
        countlist.value = JSON.parse(event.data) 
        initecharts()
    }
                
}
const submit=()=>{
   websocket.value.onsend({"userid":1,'mes':mes.value})
}
const initecharts=()=>{
    var chartDom = document.getElementById('main');
var myChart = echarts.init(chartDom);
var option;

option = {
  xAxis: {
    type: 'category',
    data:orderlist.value
  },
  yAxis: {
    type: 'value'
  },
  series: [
    {
      data: countlist.value,
      type: 'line'
    }
  ]
};

option && myChart.setOption(option);
}

onMounted(() => { 
    initwebsocket()
    initecharts() 
}) 
</script>

<style>

</style>
~~~

聊天系统

用户界面

首页加一个按钮，在线咨询，用户点击在线咨询（登录成功后操作，uuid生成一个唯一的值，存在cookie中）-》弹出一个页面，历史聊天消息，输入框点击 发送

客服登录-》咨询列表-》点击咨询列表-》已连接并且分配给这个客服人员名字-》点击用户名-》建立websocket

![image-20241107140003833](images/image-20241107140003833.png)

![image-20241107140908310](images/image-20241107140908310.png)

客服：

1.在资源表中添加资源，添加客服角色，角色配制资源，添加用户配制角色

2.客服登录-》用户列表

动态分配客服

~~~
kflist = ['1001','1002','1003']
number = hash(userid)%len(kflist)
kfid = kflist[number]

~~~

视频流传输

~~~
<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>WebSocket视频流上传</title>
</head>

<body>
    <input type="file" id="videoFile" accept="video/*">
    <button id="uploadButton">上传视频</button>

    <script>
        const videoFileInput = document.getElementById('videoFile');
        const uploadButton = document.getElementById('uploadButton');
        const socket = new WebSocket('ws://your-django-server-address:port/ws/video_upload/');

        socket.addEventListener('open', (event) => {
            console.log('WebSocket连接已打开');
        });

        socket.addEventListener('message', (event) => {
            console.log('收到服务器消息:', event.data);
        });

        uploadButton.addEventListener('click', () => {
            const file = videoFileInput.files[0];
            if (file) {
                const reader = new FileReader();
                reader.onload = function (e) {
                    const videoData = e.target.result;
                    // 假设这里需要将视频数据按照HA64格式进行编码（这里只是示例，实际编码逻辑需根据HA64定义）
                    const ha64EncodedVideo = encodeToHA64(videoData);
                    socket.send(ha64EncodedVideo);
                };
                reader.readAsArrayBuffer(file);
            } else {
                console.log('请选择要上传的视频文件');
            }
        });

        function encodeToHA64(data) {
            // 这里是一个占位函数，实际需要根据HA64的真实编码规则来实现
            return data;
        }
    </script>
</body>

</html>
~~~

echarts网址

https://echarts.apache.org/examples/zh/index.html#chart-type-bar

AI智能客服替代人工智能

~~~
用户点击在线咨询，建立一个房间号，调用rag查询答案，返回
~~~

简单

~~~python
# 1导入prompt的类
from langchain.prompts import PromptTemplate
# 导入通义大模型
from langchain_community.llms import Tongyi

def getaimes(ask):
    pp = "你是一个专业的医生，请帮我回答以下问题{mes}"
    # 实例化模板类
    promptTemplate = PromptTemplate.from_template(pp)
    # 生成prompt
    prompt = promptTemplate.format(mes=ask)
   
    # 实例化通义大模型
    tongyi = Tongyi()
    ret = tongyi.invoke(prompt)
    qmes = {"ask":"用户说"+ask,'question':ret}
    return qmes
  
  
def getaimes(ask):
  import openai
  openai.api_base = "http://localhost:8000/v1"
  openai.api_key = "none"

  
  # 不使用流式回复的请求
  response = openai.ChatCompletion.create(
      model="Qwen",
      messages=[
          {"role": "user", ask}
      ],
      stream=False,
      stop=[] # 在此处添加自定义的stop words 例如ReAct prompting时需要增加： stop=["Observation:"]。
  )
 
  return response.choices[0].message.content


def post(self,request):
    mess = json.loads(message['text'])
    userid = mess['to']
    room = userid + str(kefuid)
    channel_layer = get_channel_layer()
    ask = mess['mes']
    # 定义一个模板
    qmes = getaimes(ask)
    async_to_sync(channel_layer.group_send)(
      room,#房间组名
      {
        'type':'send_to_chrome', #消费者中处理的函数
        'data':qmes
      }
    )

~~~

rag实现

1.封装faiss,在tools下新建一个文件,faissdb.py,把以下内容内容复制进去

~~~python
# 导入所需的模块和类
from langchain.embeddings import CacheBackedEmbeddings
from langchain.storage import LocalFileStore
from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import FAISS
from langchain.embeddings.dashscope import DashScopeEmbeddings

from langchain_text_splitters import CharacterTextSplitter
from langchain_community.embeddings.dashscope import DashScopeEmbeddings


class DB:
    def __init__(self):
        # 实例化向量嵌入器
        self.embeddings = DashScopeEmbeddings()
        
        # 初始化缓存存储器
        self.store = LocalFileStore("./cache/")
        
        # 创建缓存支持的嵌入器
        self.cached_embedder = CacheBackedEmbeddings.from_bytes_store( self.embeddings, self.store, namespace=self.embeddings.model)
        
        print(self.cached_embedder)
       
    def add(self,chunks,key):
            # 创建向量存储
            db = FAISS.from_documents(chunks, self.cached_embedder)
            #以索引的方式保存
            db.save_local(key)
    def search(self,ask,key,count):
        db = FAISS.load_local(key,self.cached_embedder,allow_dangerous_deserialization=True)
        res = db.similarity_search(ask, k=count)
        return res
    
faissdb = DB()
~~~

2.模型生成一部分，pdf文档，word文档

写一个类继承APIView, 收集数据，用postman调用

~~~python
爬取数据
#doc = requests.get('')
# 加载文档并将其拆分成片段
doc = TextLoader("./doc/doctor.txt",encoding='utf-8').load()
spliter = CharacterTextSplitter("\n",chunk_size=20, chunk_overlap=5)
chunks = spliter.split_documents(doc)
faissdb.add(chunks,'movies')
~~~

3.查询

~~~python
 def getfaissmes(ask):
     # 创建向量存储
    db = FAISS.from_documents(chunks, cached_embedder)
    #以索引的方式保存
    key = 'doctors'
    db.save_local(key)
    db = FAISS.load_local(key,self.cached_embedder,allow_dangerous_deserialization=True)
    res = db.similarity_search(ask, k=3)
    print(res)
    return res  
~~~

1.数据收集

2.数据处理

3.查询的优化

~~~
1.多轮对话基于memory实现，memory内容很多，模型不知道重点
   只采用memory近三轮对话
   读取memory中的信息，写一个prompt，让模型总结前几轮对话内容，把总结好的问答写入memory中
2.由于问题描述不准确，导致找不到答案
   先用doctor.txt文档生成10个问题，读取这10个问题，切割向量化存在一个ask索引中
   用户问的时候，先根据问题去ask索引中查询相似度最高的3个问题，把这3个问题做为问题去向量数据库中查询，调用模型处理
~~~

~~~
from tools.myfaiss import myfaiss  
from langchain.memory import ConversationBufferMemory
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
memory = ConversationBufferMemory()
class TestFaissAsk(APIView):
    def post(self,request):
        
        doc = TextLoader("/Users/hanxiaobai/Downloads/dxb/h2407a/参考代码/medical/tusers/a.txt",encoding='utf-8').load()
        spliter = CharacterTextSplitter("\n",chunk_size=20, chunk_overlap=5)
        chunks = spliter.split_documents(doc)
        myfaiss.add(chunks,'movies')
        return Response({"code":200})
    def get(self,request):
        #第一种
        ask = request.GET.get("ask")
        #根据问题查询相似度最高的三个问题
        askres = myfaiss.search(ask,'ask',3)
        #查询三个问题的答案
        res = myfaiss.search(askres,'movies',3)
               
        llm = Tongyi()
        # 定义 Prompt 模板
        template = """{input}
         """
        prompt = PromptTemplate(input_variables=["input"], template=template)
        # 初始化 LLMChain
        memory.chat_memory.add_user_message(ask)
        # 将用户输入和 AI 响应添加到对话历史记录中
        inputmes = "问题是"+ask+",答案为"+str(res)
        chain = LLMChain(llm=llm, prompt=prompt, memory=memory)
        aires = chain.run(input=inputmes)
        memory.chat_memory.add_ai_message(aires)
       
        #解析memory,取最后三轮
        prompt = "内容为{mes},从以上内容中提取所有的问题和答案，帮我提取关键信息总结，返回一条问答和一条答案"
        promptTemplate = PromptTemplate.from_template(prompt)
        # 生成prompt
        prompt = promptTemplate.format(mes=str(memory))
        # 实例化通义大模型
        tongyi = Tongyi()
        ret = tongyi.invoke(prompt)
        print(ret)
        memory = ConversationBufferMemory()
        for i in ret:
            memory.chat_memory.add_user_message(i['ask'])
            memory.chat_memory.add_ai_message(aires)
        
        
        return Response({"code":200,'aires':aires})
        
~~~





#### 5.2.4 综合案例

vue代码

~~~vue
<template>
  <div id="app">
    <h1>Server-Sent Events Example</h1>
    <ul>
      <li v-for="(message, index) in messages" :key="index">{{ message }}</li>
    </ul>
  </div>
</template>

<script>
export default {
  data() {
    return {
      messages: []
    };
  },
  mounted() {
    this.connectToSSE();
  },
  methods: {
    connectToSSE() {
      const eventSource = new EventSource('http://localhost:8000/sse/?ask=小米是谁');

      eventSource.onmessage = (event) => {
        this.messages.push(event.data);
       
      };

      eventSource.onerror = (error) => {
        console.error('EventSource failed:', error);
        eventSource.close();
      };
    }
  }
};
</script>

<style>
#app {
  font-family: Avenir, Helvetica, Arial, sans-serif;
  text-align: center;
  color: #2c3e50;
  margin-top: 60px;
}
</style>
~~~

django代码

~~~python
def generate_sse_lc(chunks):
    print("####")
    for chunk in chunks:
        data = f"data: {chunk}\n\n"
        if chunk:
            yield data.encode('utf-8')
        else:
            print('____________')
            return 'no mes'
        
            
from django.http import StreamingHttpResponse
from django.views.decorators.http import require_GET           

@require_GET
def sse_notifications(request):
        query_text = request.GET.get('ask')  # 调用函数获取用户输入 
    
        # 实例化模板类
        pp = "帮我返回{res}中答案"
       
        promptTemplate = PromptTemplate.from_template(pp)
        prompt = promptTemplate.format(res=query_text)
         
            
        llm=Tongyi()
   
        chuns = llm.stream(prompt)
                   
        response = StreamingHttpResponse(
            generate_sse_lc(chuns),
            content_type="text/event-stream",
        )
        response["Cache-Control"] = "no-cache"
        return response

~~~

### fastapi代码实现

~~~
推送业务
vue  axios.post()url  接口  r.rpush('',url)
celery  r.lrange('',0,2)   
img = bdapi.()
ws.send(img)
ws.onmessage(()=>{

})
~~~



~~~python
<template>
  <div class="container">
    <h1>Vue3 + FastAPI WebSocket 通信</h1>
    
    <!-- 客户端ID输入 -->
    <div class="input-group">
      <label>客户端ID：</label>
      <input v-model="clientId" type="text" placeholder="输入你的ID" />
      <button @click="connect">连接WebSocket</button>
      <button @click="disconnect" :disabled="!isConnected">断开连接</button>
    </div>

    <!-- 消息输入和发送 -->
    <div class="input-group" :disabled="!isConnected">
      <label>发送消息：</label>
      <input v-model="message" type="text" placeholder="输入消息内容" />
      <button @click="sendMessage" :disabled="!isConnected">发送</button>
    </div>

    <!-- 消息列表 -->
    <div class="message-list">
      <h3>消息记录</h3>
      <div v-for="(msg, index) in messages" :key="index" class="message">
        {{ msg }}
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue';

// 状态管理
const clientId = ref('user' + Math.floor(Math.random() * 1000)); // 随机生成客户端ID
const message = ref('');
const messages = ref([]);
const isConnected = ref(false);
let ws = null; // WebSocket实例

// 连接WebSocket
const connect = () => {
  if (!clientId.value) {
    alert('请输入客户端ID');
    return;
  }

  // 连接后端WebSocket（注意协议：http对应ws，https对应wss）
  ws = new WebSocket(`ws://localhost:8000/ws/${clientId.value}`);

  // 连接成功
  ws.onopen = () => {
    isConnected.value = true;
    messages.value.push('✅ 已连接到服务器');
  };

  // 接收服务器消息
  ws.onmessage = (event) => {
    messages.value.push(`📥 服务器：${event.data}`);
  };

  // 连接关闭
  ws.onclose = () => {
    isConnected.value = false;
    messages.value.push('❌ 连接已断开');
  };

  // 连接错误
  ws.onerror = (error) => {
    messages.value.push(`❌ 连接错误：${error}`);
  };
};

// 断开连接
const disconnect = () => {
  if (ws) {
    ws.close();
    ws = null;
  }
};

// 发送消息到服务器
const sendMessage = () => {
  if (!message.value.trim() || !ws) return;

  ws.send(message.value);
  messages.value.push(`📤 我：${message.value}`);
  message.value = ''; // 清空输入框
};

// 页面卸载时断开连接
onUnmounted(() => {
  disconnect();
});
</script>

<style scoped>
.container {
  max-width: 800px;
  margin: 0 auto;
  padding: 20px;
}

.input-group {
  margin: 15px 0;
  display: flex;
  gap: 10px;
  align-items: center;
}

input {
  flex: 1;
  padding: 8px;
}

button {
  padding: 8px 16px;
  cursor: pointer;
}

button:disabled {
  cursor: not-allowed;
  opacity: 0.6;
}

.message-list {
  margin-top: 20px;
  border: 1px solid #eee;
  padding: 10px;
  border-radius: 4px;
  max-height: 400px;
  overflow-y: auto;
}

.message {
  margin: 5px 0;
  padding: 8px;
  background: #f5f5f5;
  border-radius: 4px;
}
</style>
~~~

~~~python
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Dict
import asyncio

app = FastAPI(title="Vue3 + FastAPI WebSocket")

# 解决跨域问题
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Vue 前端地址
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 存储所有活跃的 WebSocket 连接
active_connections: List[WebSocket] = []
# 存储客户端ID与连接的映射（可选，用于定向推送）
client_connections: Dict[str, WebSocket] = {}


# 广播消息给所有连接的客户端
async def broadcast(message: str):
    for connection in active_connections:
        await connection.send_text(message)


# 定向推送消息给指定客户端
async def send_to_client(client_id: str, message: str):
    if client_id in client_connections:
        await client_connections[client_id].send_text(message)


@app.websocket("/ws/{client_id}")
async def websocket_endpoint(websocket: WebSocket, client_id: str):
    # 接受客户端连接
    await websocket.accept()
    # 存储连接
    active_connections.append(websocket)
    client_connections[client_id] = websocket
    print(f"客户端 {client_id} 已连接，当前连接数：{len(active_connections)}")

    try:
        while True:
            # 接收客户端发送的消息
            data = await websocket.receive_text()
            print(f"收到客户端 {client_id} 的消息：{data}")

            # 1. 回复当前客户端（单独回应）
            await websocket.send_text(f"服务器已收到你的消息：{data}")

            # 2. 广播给所有客户端（可选）
            # await broadcast(f"客户端 {client_id} 说：{data}")

            # 3. 模拟服务器主动推送（5秒后推送一条消息）
            await asyncio.sleep(5)
            await websocket.send_text(f"服务器主动推送：你5秒前发送了「{data}」")

    except WebSocketDisconnect:
        # 客户端断开连时清理连接
        active_connections.remove(websocket)
        client_connections.pop(client_id, None)
        print(f"客户端 {client_id} 已断开，当前连接数：{len(active_connections)}")


# 提供一个HTTP接口，用于外部触发服务器推送（可选）
@app.post("/push/{client_id}")
async def push_to_client(client_id: str, message: str):
    for client_id in client_connections:
        await send_to_client(client_id, f"管理员推送：{message}")
        return {"status": "success", "message": f"已向 {client_id} 推送消息"}
    return {"status": "error", "message": f"客户端 {client_id} 未连接"}
 
   
~~~

vue代码

~~~python
<template>

  <div>{{mes}}</div>
  
</template>

<script  setup>
import { ref,onMounted } from 'vue'
// 假设的验证码图片地址，实际可通过接口获取
const mes = ref('')
const ws=ref()

const connect = () => {
  ws.value = new WebSocket('ws://127.0.0.1:8000/ws/123')

  
  ws.value.onopen = () => {
    console.log('连接成功');
  }

  ws.value.onmessage = (event) => {
    console.log("收到消息")
    console.log("收到消息：", event.data);
  }

  ws.value.onerror = (err) => {
    console.log(err)
}

    ws.value.onclose = () => {
    console.log('连接已关闭');
    }
}

onMounted(() => {
  connect()
})

</script>

<style>

</style>
~~~

在aps中调用ws发送信息

~~~python
import uvicorn
import threading
import datetime
import time
import asyncio
from typing import Dict
from fastapi import FastAPI, Request, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from tortoise.contrib.fastapi import register_tortoise
from apscheduler.schedulers.background import BackgroundScheduler

# 导入你的本地模块（请确保这些文件存在，若暂时缺失可注释后调试）
from views.users import user_router
from config.con import TORTOISE_ORM
from tasks import periodic_task

# ===================== 全局变量定义（线程安全优化） =====================
# 存储客户端ID与连接的映射
client_connections: Dict[str, WebSocket] = {}
# 线程安全锁，用于保护client_connections的读写操作
conn_lock = threading.Lock()
# 全局存储FastAPI主线程的事件循环
main_event_loop = None

# ===================== FastAPI应用初始化 =====================
app = FastAPI()

# 注册Tortoise ORM
register_tortoise(
    app,
    config=TORTOISE_ORM,
    # generate_schemas=True,  # 生产环境关闭
    # add_exception_handlers=True,  # 生产环境关闭
)

# 包含用户路由
app.include_router(user_router)

# 配置CORS中间件
origins = ["*"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ===================== HTTP中间件 =====================
@app.middleware("http")
async def m2(request: Request, call_next):
    # 请求处理
    print("m2 request")
    # 可在此处添加token校验逻辑，示例：
    # token = request.headers.get("Authorization")
    # if not token:
    #     return Response(status_code=401, content="未授权")
    response = await call_next(request)
    # 响应处理
    # response.headers["author"] = "moluo"
    # print("m2 response")
    return response

# ===================== 基础HTTP接口 =====================
@app.get("/")
def read_root():
    return {"Hello": "World"}

# 手动触发任务接口
@app.get("/trigger-task")
async def trigger_task():
    task = periodic_task.delay()  # 异步触发任务
    return {
        "task_id": task.id,
        "message": "任务已提交，可通过任务ID查询结果"
    }

# ===================== 定时任务相关（优化异步执行与线程安全） =====================
# 初始化APScheduler调度器
scheduler = BackgroundScheduler()

# 定时任务：打印当前时间并定向推送消息
async def print_current_time():
    print("#####%%%")
    await send_to_client("123", f"管理员3333推送：当前时间 {datetime.datetime.now()}")

# 耗时任务示例
def heavy_task():
    """示例：耗时任务（演示调度器的异步执行）"""
    print("开始执行耗时任务...")
    time.sleep(3)  # 模拟耗时操作
    print("耗时任务执行完成")

# 向调度器添加任务
def add_jobs():
    # 任务1：每隔13秒执行一次（间隔触发）
    scheduler.add_job(
        func=run_async_function_safely,
        trigger="interval",
        seconds=13,
        id="time_printer",
        args=[print_current_time]
    )

    # 任务2：每天12:30执行（CRON触发）
    scheduler.add_job(
        func=heavy_task,
        trigger="cron",
        hour=12,
        minute=30,
        id="daily_task"
    )

# 安全运行异步函数（复用主线程事件循环）
def run_async_function_safely(async_func):
    """通过主线程事件循环执行异步任务，保证全局变量访问一致性"""
    if main_event_loop and main_event_loop.is_running():
        # 线程安全地向主线程事件循环提交异步任务
        main_event_loop.call_soon_threadsafe(
            lambda: asyncio.create_task(async_func())
        )
    else:
        print("主线程事件循环未运行，无法执行异步任务")

# ===================== WebSocket相关（线程安全优化） =====================
# 定向推送消息给指定客户端
async def send_to_client(client_id: str, message: str):
    print("######")
    # 加锁读取连接字典，保证线程安全
    with conn_lock:
        current_connections = list(client_connections.keys())
        print("当前连接数:", len(client_connections))
        print("客户端连接列表:", current_connections)
        print("目标客户端ID:", client_id)
        if client_id not in client_connections:
            print(f"客户端 {client_id} 未连接")
            return False
        websocket = client_connections[client_id]
    
    try:
        print("发送消息")
        await websocket.send_text(message)
        print(f"消息发送成功: {message}")
        return True
    except Exception as e:
        print(f"消息发送失败: {e}")
        # 加锁清理无效连接
        with conn_lock:
            client_connections.pop(client_id, None)
        return False

# WebSocket端点
@app.websocket("/ws/{client_id}")
async def websocket_endpoint(websocket: WebSocket, client_id: str):
    # 接受客户端连接
    await websocket.accept()
    # 加锁保存连接，保证线程安全
    with conn_lock:
        client_connections[client_id] = websocket
        current_conn_count = len(client_connections)
        current_conn_list = list(client_connections.keys())
        print(f"客户端 {client_id} 已连接，当前连接数：{current_conn_count}")
        print(f"当前连接列表：{current_conn_list}")

    try:
        while True:
            # 接收客户端发送的消息
            data = await websocket.receive_text()
            print(f"收到客户端 {client_id} 的消息：{data}")

            # 回复当前客户端
            await websocket.send_text(f"服务器已收到你的消息：{data}")
    except WebSocketDisconnect:
        # 客户端断开连接时，加锁清理连接
        with conn_lock:
            client_connections.pop(client_id, None)
            current_conn_count = len(client_connections)
            current_conn_list = list(client_connections.keys())
            print(f"客户端 {client_id} 已断开，当前连接数：{current_conn_count}")
            print(f"当前连接列表：{current_conn_list}")

# HTTP接口触发定向推送
@app.get("/push/")
async def push_to_client(client_id: str, message: str):
    # 加锁判断客户端是否存在
    with conn_lock:
        if client_id not in client_connections:
            return {"status": "error", "message": f"客户端 {client_id} 未连接"}
    
    await send_to_client(client_id, f"管理员推送：{message}")
    return {"status": "success", "message": f"已向 {client_id} 推送消息"}

# ===================== 应用生命周期事件 =====================
@app.on_event("startup")
def startup_event():
    """应用启动时，保存主线程事件循环、启动调度器"""
    global main_event_loop
    # 获取并保存主线程的异步事件循环
    main_event_loop = asyncio.get_event_loop()
    # 添加并启动定时任务
    add_jobs()
    scheduler.start()
    print("调度器已启动，主线程事件循环已保存")

@app.on_event("shutdown")
def shutdown_event():
    """应用关闭时，关闭调度器"""
    scheduler.shutdown()
    print("调度器已关闭")

# ===================== 启动应用 =====================
if __name__ == '__main__':
    # 修正原有中文括号问题，使用英文括号
    uvicorn.run("main:app", host="127.0.0.1", port=8003, reload=True)
~~~



### **代理人业绩实时排名与竞赛**

**业务价值**：激励代理人通过实时排名了解自身业绩，参与团队竞赛（如 “月度保费冲刺”）。

**实现方案**：

- 后端：每 5 分钟通过 WebSocket 推送代理人的实时业绩数据（保费、保单数、排名变化），并计算团队达标率。
- 前端：
  - ECharts 柱状图展示 “TOP 10 代理人保费排名”，数据更新时柱状图高度动态变化（如排名上升时标绿，下降时标红）。
  - 雷达图展示个人业绩与团队平均水平的差距（如保费、件均、续保率等维度）。
- 典型交互：代理人点击自己的名字，显示业绩趋势曲线（今日 / 本周 / 本月）及待跟进客户列表

~~~
代理人员列表
保费列表

用户表
保险分类表
保险表
代理人表

用户订单表
用户id   保险id   合同编号  订单添加时间   开始时间   结束时间  金额  支付方式 状态 代理人id

select 代理人id,sum(money) from orders  where  pay_status=2 and create_time>='2025-9-1 00:00:00' group  by  代理人id  

定时任务每天晚上1点获取昨天的数据


综合信息表
代理人id  名字   总单数   总金额
~~~

