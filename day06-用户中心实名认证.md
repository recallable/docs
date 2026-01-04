### 1.用户中心

实名认证、内容审核、

~~~
医疗平台，有急速问诊，在线挂号功能，需要用户提供身份信息，为了身份信息没有问题。有两个安全策略，人脸识别，上传身份证图片，调用百度实名认证接口，用人脸照片和身份证图像对比。
~~~

![image-20241129085704945](/Users/hanxiaobai/Library/Application Support/typora-user-images/image-20241129085704945.png)

同步实现流程

~~~
1.用户表中加一个字段，是否实名认证。
2.创建一张表，userid  身份证号  姓名  图片地址
3.写一个页面，上传身份证照片（七牛云），调用百度api接口识别，返回姓名证件号显示在页面中
4.点击确定写入身份认证表，更新用户中的否实名认证为已经认证

~~~



### 七牛云

~~~
安全问题
防盗链设置
http://jy.com/1.jpg
域名：  http://jy.com/
       http://stu.jy.com/


http://abc.com
<a href="http://42434.com/1.jpg">asdf</a>
~~~



https://developer.qiniu.com/

![image-20250724152337283](/Users/hanxiaobai/Library/Application Support/typora-user-images/image-20250724152337283.png)

~~~
// 七牛云上传地址说明：
// 华东：https://upload.qiniup.com
// 华北：https://upload-z1.qiniup.com
// 华南：https://upload-z2.qiniup.com
// 北美：https://upload-na0.qiniup.com
// 东南亚：https://upload-as0.qiniup.com
~~~

安装模块

~~~
pip install qiniu
~~~

生成token

~~~python
def qiniu_token():
    # -*- coding: utf-8 -*-
    # flake8: noqa

    from qiniu import Auth

    #需要填写你的 Access Key 和 Secret Key
    access_key = '10XJP3-oMzY2Ghrwsm6nc-fr1OKu_-HcRwweQ1AB'
    secret_key = 'L3yUOFzGq3zJwqy924JPvMg61H88COZZ8feUcAJj'

    #构建鉴权对象
    q = Auth(access_key, secret_key)

    #要上传的空间
    bucket_name = 'h2407a'

    #3600为token过期时间，秒为单位。3600等于一小时
    token = q.upload_token(bucket_name, 3600)

    return token

~~~

获取token

~~~Python
from qiniu import Auth
class QnToken(APIView):
    def get(self,request):
         #需要填写你的 Access Key 和 Secret Key
        access_key = '10XJP3-oMzY2Ghrwsm6nc-fr1OKu_-HcRwweQ1AB'
        secret_key = 'L3yUOFzGq3zJwqy924JPvMg61H88COZZ8feUcAJj'
        #构建鉴权对象
        q = Auth(access_key, secret_key)
        #要上传的空间
        bucket_name = 'h2402a'

        #3600为token过期时间，秒为单位。3600等于一小时
        token = q.upload_token(bucket_name)
        return Response({"code":10000,'data':token})
~~~

vue页面上传

~~~vue
<template>
  <div>
    <van-uploader
      :after-read="afterRead"
      :max-count="1"
      :preview-size="100"
      multiple
    >
      
      
      <template #upload>
        <van-button type="primary">上传图片</van-button>
      </template>
    </van-uploader>
<img :src="imgurl"/>
  </div>
</template>

<script setup>
import { ref,onMounted } from 'vue';
import  http  from '../http'

const token=ref('')
const imgurl=ref('')
// 七牛云配置

const getqntoken=()=>{
  http.get('qiniuToken/').then(res=>{
    token.value=res.data.token
  })
}
// 处理图片读取完成后的逻辑
const afterRead = (file) => {
  alert(token.value)
  const fdata = new FormData()
  fdata.append('token',token.value)
  fdata.append('file',file.file)
  http.post('http://up-z2.qiniup.com/',fdata).then(res=>{
    console.log(res);
    imgurl.value="http://swyjz14na.hn-bkt.clouddn.com/"+res.data.key
  })
};

onMounted(()=>{
  getqntoken()
})
</script>

<style scoped>
/* 可以添加一些样式来美化界面 */
</style>
~~~

Element ui

~~~vue
 <template>
  <div>
   <el-upload
  class="avatar-uploader"
  action="https://upload-z1.qiniup.com"
  :show-file-list="false"
  :on-success="handleAvatarSuccess"
  :before-upload="beforeAvatarUpload"
  :data="updata"
  >
  <img v-if="imageUrl" :src="imageUrl" class="avatar" width=200 height=200>
  
  
  </div>
</template>

<script setup>
import { ref,onMounted } from 'vue';
import  http  from '../http'

const token=ref('')
const imgurl=ref('')
const updata=ref({"token":''})
// 七牛云配置

const getqntoken=()=>{
  http.get('qiniuToken/').then(res=>{
    updata.value.token=res.data.token
  })
}
// 处理图片读取完成后的逻辑
const handleAvatarSuccess = (res) => {
   imgurl.value="http://swyjz14na.hn-bkt.clouddn.com/"+res.key
};

onMounted(()=>{
  getqntoken()
})
</script>

<style scoped>
/* 可以添加一些样式来美化界面 */
</style>
~~~



登录百度开放平台

https://cloud.baidu.com/?_=1732845780237

![image-20241129100425344](/Users/hanxiaobai/Library/Application Support/typora-user-images/image-20241129100425344.png)

百度api接口测试地址

https://console.bce.baidu.com/support/#/api?product=AI&project=%E6%96%87%E5%AD%97%E8%AF%86%E5%88%AB&parent=%E5%8D%A1%E8%AF%81OCR&api=rest%2F2.0%2Focr%2Fv1%2Fidcard&method=post

### Baiduapi.py

~~~python
import requests,json
class BaiduApi():
    def __init__(self):
        self.API_KEY = "pUuuJK4QPnSL3JJHLVB1aRZ5"
        self.SECRET_KEY = "rv6oVtOXgjbNioRQSRJWk5dF9CbzZotV"


    def get_access_token(self):
        """
    使用 AK，SK 生成鉴权签名（Access Token）
    :return: access_token，或是None(如果错误)
    """
        url = "https://aip.baidubce.com/oauth/2.0/token"
        params = {"grant_type": "client_credentials", "client_id": self.API_KEY, "client_secret": self.SECRET_KEY}
        return str(requests.post(url, params=params).json().get("access_token"))

    #身份证验证
    def idcard(self,picurl):
        
        url = "https://aip.baidubce.com/rest/2.0/ocr/v1/idcard?access_token=" + self.get_access_token()
    
        # image 可以通过 get_file_content_as_base64("C:\fakepath\1.png",True) 方法获取
        payload='id_card_side=front&url=%s&detect_ps=false&detect_risk=false&detect_quality=false&detect_photo=false&detect_card=false&detect_direction=false'%(picurl)
        headers = {
            'Content-Type': 'application/x-www-form-urlencoded',
            'Accept': 'application/json'
        }
        
       
        
        
        response = requests.request("POST", url, headers=headers, data=payload)
        data = json.loads(response.text)
        if data['code'] == 10000:
          name = data['words_result'][0]['words']
          code = data['words_result'][1]['words']
          return {"code":200,"name":name,'code':code}
        return {"code":10010,'mes':"识别出错"}

    #文字识别
    def fontmessage(self,picurl):
        url = "https://aip.baidubce.com/rest/2.0/ocr/v1/accurate_basic?access_token=" + self.get_access_token()
    
        payload='url=%s&detect_direction=false&paragraph=false&probability=false'%(picurl)
        headers = {
            'Content-Type': 'application/x-www-form-urlencoded',
            'Accept': 'application/json'
        }
        response = requests.request("POST", url, headers=headers, data=payload)
        data = json.loads(response.text)
        name = data['words_result'][0]['words']
        code = data['words_result'][1]['words']
        return {"name":name,'code':code}

bdapi = BaiduApi()
from urllib.parse import quote
url=qoute("http://shfc1pnzg.hb-bkt.clouddn.com/1.png")
data = bdapi.fontmessage(url)
# print(data)
    
~~~

项目中使用

~~~
from tools.  import bdapi
class BaiDuAPICard():
    def get():
       picurl =''
       res=bdapi.idcard(picurl)
       return Response(res)
       
       
~~~

### 遇到的问题

~~~
qps  2   每秒可以处理2个请求，假如我们平台每秒有10个人实名认证
~~~

### qps三种解决方案

~~~
1.队列 先进先出  异步，削峰，解耦
同一时刻流量大，每个都需要单独处理

2.锁
首页新闻，商品缓存，信息一样就用锁
news = r.get()
if news:
   return 
else:
    if setnx():
      News.query.all()
      r.set()
    time.sleep()


3.分步式架构
redis集群，mysql读写分离，ngnix负载均衡，微服务架构
一个旅游平台
用户模块
搜索
秒杀
酒店
机票
单台服务器不能满足需求，加多台服务器，每台服务器上部署的都是这个项目
微服务架构

用户模块项目  192.168.1.1

搜索
酒店   192.168.1.3
机票

秒杀项目  192.168.1.2

网关配制192.168.1.4  www.jy.com  192.168.1.4   www.jy.com/users
{“users”:'192.168.1.1',"":"","":""}


~~~

### 异步实现步骤

百度api+队列实现qps限制流程

~~~
1.用户表中加一个字段，是否实名认证。
2.创建一张表，userid  身份证号  姓名  图片地址
3.写一个页面，上传身份证照片（七牛云），获取到图片地址，请求接口处理
4.接口
   （1）获取到userid和图片地址
   （2）把userid,图片地址写入到实名认证表中
   （3）把图片地址存入队列中，返回正在处理
5.celery写一个定时任务，每秒执行一次
		从队列中每次读取2个地址，调用百度api接口识别，获取到姓名证件号，存入redis中字符串，Key：图片地址，value:json.dumps({"name":"","idcard":""})
		
6.写一个查询的接口，参数是图片地址，获取到图片地址查询redis如果存在直接返回，如果不存在返回404
7.Vue写一个定时任务var  t = setInterval(()=>{ axios.get('查询接口?imgurl=').then(res=>{

if (res.code == 200){
		clearInterval(t)
}
})},1000)
			
4.点击确定写入身份认证表，更新用户中的否实名认证为已经认证
~~~

### myredis.py

~~~python

from redis import Redis, ConnectionPool

class Mredis():
    def __init__(self):
        self.pool = ConnectionPool(host='localhost', port=6379, db=0)
        self.r = Redis(connection_pool=self.pool)
        # self.r = Redis(host='124.71.227.70',port=6379)

    #字符串 添加  获取  删除  自增  自减 
    def set_str(self,key,value):
        return self.r.set(key,value)

    #times单位为秒
    def setex_str(self,key,times,value):
        return self.r.setex(key,times,value)
    
    def setnx_str(self,key,value):
        return self.r.setnx(key,value)
    
    def str_incr(self,key,value):
        return self.r.incr(key,value)

    def get_str(self,key):
        value = self.r.get(key)
        if value:
            value = value.decode()
        return value


    #加
    def incr_str(self,key,count):
        return self.r.incr(key,count)

    def decr_str(self,key,count):
        return self.r.decr(key,count)
    def str_del(self,key):
        return self.r.delete(key)


    #hash,添加
    def hash_add(self,key,field,value):
        return self.r.hset(key,field,value)

    #获取对象的所有属性
    def hash_getall(self,key):
        return self.r.hgetall(key)
    #获取对象的某个属性的值
    def hash_getone(self,key,field):
        return self.r.hget(key,field)
    #删除对象的某个属性
    def hash_hdel(self,key,field):
        return self.r.hdel(key,field)
    #模糊查询
    def get_key(self,key):
        return self.r.keys(key)

    #list
    def list_rpush(self,key,value):
        return self.r.rpush(key,value)

    def list_pop(self,key):
        return self.r.lpop(key)

    def list_lrange(self,key,min,max):
        return self.r.lrange(key,min,max)

    def list_len(self,key):
        return self.r.llen(key)

    def list_del(self,key,field):
        return self.r.lrem(key,-1,field)

    def list_rpoplpush(self,list1,list2):
        return self.r.rpoplpush(list1,list2)

    #zset
    def zset_zadd(self,key,score,value):
        map={value:score}
        return self.r.zadd(key,mapping=map)

    def zset_zrem(self,key,value):
        return self.r.zrem(key,value)

    def zset_zrangebyscore(self,key,min,max):
        return self.r.zrangebyscore(key,min,max)


    #原子性操作的方法
# import time
r = Mredis()
~~~

写一个接口，写入队列

~~~
class Idcard(APIView):
		def get(self,request):
		    url = request.GET.get("url")
		    r.list_push('baidulist',url)
		    return Response({"code":200,"mes":"正在处理中请"})
~~~

(2)celery启动一个定时任务，或者延时任务
            每秒读取一次，一次从队列中读取前10条记录，调用百度接口处理
            把结果存入redis，key图片地址,value json.dumps({"name":'234','code':'222'})

~~~
class Baidumessage(APIView):
		def get(self,request):
		   while true:
		         list = r.lrange('',0,10)
		         for i in list:
		              mes = baiduapi.idcard(i)
		              r.set_str(i,json.dumps(mes))
		         time.sleep(1)     
~~~



 (3)写一个查询的接口，vue调用查询接口，参数图片地址，查询redis,返回结果

~~~
class Idcard(APIView):
    def get(self,request):
        #获取图片url
        url = request.GET.get('picurl')
        #调用百度api处理{"name":,}
        mes = r.get_str(url)
        #返回数据
        return Response({"code":200,"userinfo":mes})
~~~

### 9.1 Celery介绍

**Celery**的核心组件包括：

1. 任务（Tasks）：定义了要异步执行的功能。它们通常是一个普通的Python函数，通过装饰器标记为Celery任务。
2. 工作者（Workers）：运行在后台的进程，不断地从消息队列中取出任务并执行。你可以运行多个工作者来并行处理任务。
3. 消息中间件（Message Broker）：用于接收任务并将它们放入队列中，同时负责结果的存储。Celery 支持多种中间件，如RabbitMQ、Redis、Amazon SQS等。
4. 任务结果后端（Result Backend）：用于存储任务的结果，以便任务完成后可以查询。后端可以是数据库、缓存系统等，Celery支持包括Redis、RabbitMQ、SQLAlchemy在内的多种存储方式。

**Celery的整体流程**大致如下：

- 应用程序将一个任务添加到任务队列中。
- 消息中间件接收这个任务并将它存储在适当的消息队列里。
- Celery 工作者监听这些队列，一旦发现新任务，就会取出并执行它。
- 任务执行的结果可以被存储在结果后端，供后续查询。

Celery 支持任务的链式执行、定时任务（使用celery beat）、任务优先级设置、任务结果的跟踪和重试机制等高级特性，非常适合需要高性能异步处理和任务调度的场景。

**后端实现思路:**

1. 任务定义与执行

- 清晰的任务划分：根据业务需求定义清晰的任务模块，每个任务应专注单一职责，易于理解和维护。
- 任务装饰器：利用Celery提供的@task装饰器来定义任务函数，指定任务的队列、执行选项等。
- 异步与同步混合策略：根据任务性质决定是否采用异步执行，对于需要即时响应的操作考虑同步执行或使用回调机制。

2. 消息中间件选择与配置

- 选择合适的消息中间件：根据项目规模、可用资源和技术栈选择最适合的中间件，如RabbitMQ、Redis或SQS。
- 高可用配置：确保中间件集群的高可用性和容错能力，避免单点故障。
- 性能调优：根据消息量和延迟要求调整中间件的配置，比如队列持久化策略、消息过期时间等。

3. 任务结果存储与查询

- 选择结果后端：根据需求选择合适的结果存储方案，如Redis、RabbitMQ（仅限简单结果）、SQL数据库或Celery的自定义后端。
- 结果处理策略：设计结果的保存策略，如是否需要持久化、结果的TTL（生存时间）等。
- 结果查询API：为前端或其它服务提供查询任务状态和结果的接口。

4. 任务调度与定时任务

- 使用CeleryBeat：配置Celery Beat作为定时任务调度器，安排周期性任务。
- 灵活的调度策略：根据需求实现复杂的调度逻辑，如基于时间、事件或条件的任务触发。

5. 监控与日志

- 实施监控：集成监控工具如Prometheus、Grafana或 Flower（Celery的可视化监控工具），监控任务执行状态、性能指标和错误。
- 日志记录：确保任务执行过程中的日志记录详尽且结构良好，便于问题排查。

6. 错误处理与重试策略

- 异常捕获：实现全局异常处理机制，记录错误并采取适当措施，如重试、告警或记录失败任务。
- 重试策略：为任务配置合理的重试次数、重试间隔和失败后的处理逻辑，如死信队列处理。

7. 扩展性与性能优化

- 水平扩展：设计支持轻松增加工作者节点的架构，以应对负载增长。
- 资源优化：合理分配任务给工作者，避免资源争抢，根据任务类型和资源消耗优化分配策略。
- 并发控制：根据硬件资源和任务特性调整工作者的并发数，平衡吞吐量与资源使用。

**后端接口信息:**

**接口地址**:`/getcelery

**请求方式**:`GET`

**请求数据类型**:`application/x-www-form-urlencoded`

**响应数据类型**:`*/*`

Celery是一个功能完备即插即用的分布式异步任务队列框架。它适用于异步处理问题，当大批量发送邮件/短信等网络请求、或者大文件上传, 批图图像处理等等一些比较耗时的操作，我们可将其异步执行，这样的话原来的项目程序在执行过程中就不会因为耗时任务而形成阻塞，导致出现请求堆积过多的问题。celery通常用于实现异步执行耗时任务或定时任务。

目前最新稳定版本为：5.2.x 

项目仓库：https://github.com/celery/celery/

官方文档：https://docs.celeryproject.org/en/latest/

中文文档（3.1）：http://docs.jinkan.org/docs/celery/getting-started/index.html 

Celery的特点是：

- 简单，易于使用和维护，有丰富的文档，是python开发中非常热门的异步任务框架，所以网上资料非常多。
- 高效，支持多线程、多进程、协程模式运行，单个celery worker进程每分钟可以处理数百万个任务。
- 灵活，celery中几乎每个部分都可以支持自定义扩展配置。

Celery在工作中的作用：应用解耦，异步处理，流量削锋，消息通讯

```python
Celery就是使用python编写的应用程序，用于异步执行任务（函数）代码的，任务的来源是第三方应用（服务端django这样的程序）通过消息(任务)进行通信。

celery通常使用一个叫Broker(中间人/消息中间件/消息队列/任务队列)来协助clients(任务的发出者/客户端)和worker(任务的处理者/工作进程).
clients发出消息到消息队列broker中，worker会以轮询的方式读取并处理broker中的消息（当然，专业的消息中间件可以实现派发消息给worker去处理）。

clients ---> 消息 --> Broker(消息队列) -----> 消息 ---> Worker工作进程(celery运行起来的)

消息队列（Message Queue），也叫消息队列中间件，简称消息中间件，它是一个独立运行的程序，表示在消息的传输过程中保存消息的容器，在各种编程语言中都有对应的实现方案，是目前开发中最常用的一种保存消息的技术手段。

所谓的消息，是指代在两台计算机或2个应用程序之间传送的数据。消息可以非常简单，例如文本字符串或者数字，也可以是更复杂的json数据或hash数据等。
所谓的队列，是一种先进先出、后进后出的数据结构，python中的list数据类型就可以很方便地用来实现队列结构。
目前开发中，使用较多的消息队列有RabbitMQ，Kafka，RocketMQ，MetaMQ，ZeroMQ，ActiveMQ等，当然像redis、mysql、postgreSQL、MongoDB等也可以充当消息中间件，但是相对而言，没有上面那么专业和性能稳定。

并发任务的数量在10k以下的，直接使用redis
并发任务10k以上，1000k以下的，直接使用RabbitMQ
并发任务1000k以上的，直接使用RocketMQ
```



**Celery**的组成架构

Celery的运行架构由三部分组成，消息队列（message broker），任务执行单元（worker）和任务执行结果存储（task result store）组成。

![image-20251224155825399](images/image-20251224155825399.png)

![img](images/3222.png)
![image-20210915163601802](images/image-20210915163601802.png)

```python
一个celery系统可以包含很多的worker和broker
Celery本身不提供消息队列功能，但是可以很方便地和第三方提供的消息中间件进行集成，包括Redis,RabbitMQ,RocketMQ等
```

### 9.2 安装

```python
pip3 install -U celery -i  https://pypi.tuna.tsinghua.edu.cn/simple
```

### FastAPI 集成 Celery 实现每秒执行的定时任务

你需要实现 FastAPI 与 Celery 的整合，并配置每秒执行的定时任务，下面将从依赖安装、项目配置、任务定义到服务启动给出完整可落地的方案。

## 一、安装核心依赖

首先安装所需 Python 包，Celery 需要消息中间件（此处选用 Redis，轻量易用），FastAPI 及运行依赖：

```bash
pip install fastapi uvicorn celery redis
```

## 二、项目结构设计

```plaintext
project/
├── main.py          # FastAPI 应用入口
├── celery_app.py    # Celery 实例配置
└── tasks.py         # 定时任务定义
```

## 三、核心配置实现

### 1. Celery 实例配置（celery_app.py）

这里配置消息中间件（broker）、结果存储（backend）、时区及定时任务调度规则：

```python
from celery import Celery
from celery.schedules import timedelta

# 初始化Celery实例，指定任务模块
app = Celery(
    "fastapi_celery_tasks",
    broker="redis://localhost:6379/0",  # Redis 作为消息中间件
    backend="redis://localhost:6379/1",  # Redis 存储任务结果
    include=["tasks"]  # 包含任务文件
)

# Celery 全局配置
app.conf.update(
    timezone="Asia/Shanghai",  # 设置时区（避免定时任务时间偏差）
    enable_utc=False,
    beat_schedule={  # 定时任务调度表（beat调度器使用）
        # 任务名称，可自定义
        "every_second_task": {
            "task": "tasks.periodic_task",  # 关联tasks.py中的任务函数
            "schedule": timedelta(seconds=1),  # 每秒执行一次（支持int类型，1即为1秒）
            # "args": (1, 2)  # 任务所需参数（可选）
        }
    }
)

# 也可直接用整数指定调度间隔（等价于timedelta(seconds=1)）
# app.conf.beat_schedule["every_second_task"]["schedule"] = 1
```

### 2. 定时任务定义（tasks.py）

定义具体要执行的任务逻辑，需从 Celery 实例导入装饰器：

```python
from celery_app import app
import datetime

# 定义Celery任务，使用app.task装饰器
@app.task(name="tasks.periodic_task")  # 任务名称需与celery_app中的配置对应
def periodic_task():
    """每秒执行的定时任务"""
    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")
    task_result = f"定时任务执行成功，当前时间：{current_time}"
    print(task_result)  # 控制台输出（方便调试）
    return task_result  # 任务结果会存储到backend（Redis）中
```

### 3. FastAPI 应用集成（main.py）

FastAPI 主应用，可添加接口查看任务状态（可选，核心是集成 Celery）：

```python
from fastapi import FastAPI
from celery_app import app as celery_app
from tasks import periodic_task

app = FastAPI(title="FastAPI + Celery 定时任务示例")

# 可选：添加接口手动触发任务（非定时，仅用于测试）
@app.get("/trigger-task")
async def trigger_task():
    task = periodic_task.delay()  # 异步触发任务
    return {
        "task_id": task.id,
        "message": "任务已提交，可通过任务ID查询结果"
    }

# 可选：添加接口查询任务结果
@app.get("/task-result/{task_id}")
async def get_task_result(task_id: str):
    task = celery_app.AsyncResult(task_id)
    if task.state == "SUCCESS":
        return {
            "task_id": task_id,
            "state": task.state,
            "result": task.result
        }
    return {
        "task_id": task_id,
        "state": task.state,
        "message": "任务未完成或不存在"
    }

# 启动FastAPI时无需额外配置Celery，Celery通过独立命令启动
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
```

## 四、服务启动步骤（关键！）

Celery 定时任务需要两个进程配合：**beat 调度器**（负责定时分发任务）和**worker 工作进程**（负责执行任务），再加上 FastAPI 服务和 Redis 服务，启动顺序如下：

### 1. 启动 Redis 服务（前提条件）

- Windows：启动 Redis-server.exe
- Linux/Mac：终端执行 `redis-server`

### 2. 启动 Celery Worker（执行任务）

在项目根目录打开终端，执行命令：

```bash
# 格式：celery -A <celery实例所在文件> worker --loglevel=日志级别
celery -A celery_app worker --loglevel=info
# 若Windows系统出现兼容性问题，添加 -P eventlet 参数
# celery -A celery_app worker --loglevel=info -P eventlet
```

### 3. 启动 Celery Beat（调度定时任务）

新建一个终端（不要关闭 worker），执行命令：

```bash
# 格式：celery -A <celery实例所在文件> beat --loglevel=日志级别
celery -A celery_app beat --loglevel=info
```

### 4. 启动 FastAPI 服务（可选，若需接口交互）

```bash
uvicorn main:app --reload --host=0.0.0.0 --port=8000
```

###   定时框架 **APScheduler**

在 FastAPI 中实现定时任务，最常用的方案是结合 **APScheduler**（一个轻量级的 Python 定时任务库），它支持多种触发方式（间隔、定时、CRON 表达式等），且能无缝集成到 FastAPI 中。

APScheduler（Advanced Python Scheduler）是一个轻量级但功能强大的 Python 定时任务调度库，用于在指定时间或周期性地执行任务。它支持多种触发方式、灵活的任务管理和跨平台运行，是 Python 中实现定时任务的主流选择之一。

### 核心定位

APScheduler 的核心目标是：**让开发者能以简单的方式定义 “何时执行任务” 和 “执行什么任务”**，无需手动处理时间计算、线程 / 进程调度等底层逻辑。

### 核心组件

APScheduler 的功能由 4 个核心组件协同实现，理解它们是掌握 APScheduler 的关键：

#### 1. 调度器（Scheduler）

- **作用**：整个调度系统的 “大脑”，负责协调触发器、任务存储和执行器的工作。

- **功能**：接收任务定义、根据触发器规则计算执行时间、通过执行器运行任务、并将任务状态存储到任务存储中。

- 常用类型

  ：

  - `BackgroundScheduler`：在后台线程中运行，不阻塞主线程（适合 Web 应用如 FastAPI、Flask）。
  - `BlockingScheduler`：阻塞当前线程（适合独立脚本，运行后会一直等待任务执行）。
  - `AsyncIOScheduler`：适用于 asyncio 异步环境。
  - `TornadoScheduler`/`TwistedScheduler`：分别适配 Tornado、Twisted 框架。

#### 2. 触发器（Triggers）

- **作用**：定义任务 “何时执行” 的规则，决定任务的触发时间。

- 内置 3 种核心类型

  ：

  - `date`

    ：在特定时间点执行一次

    （如 2023-12-31 23:59:59）。

    示例：

    ```
    trigger='date', run_date=datetime(2023, 12, 31, 23, 59, 59)
    ```

  - `interval`

    ：按固定时间间隔重复执行

    （如每 5 秒、每 10 分钟）。

    支持参数：

    ```
    weeks
    ```

    /

    ```
    days
    ```

    /

    ```
    hours
    ```

    /

    ```
    minutes
    ```

    /

    ```
    seconds
    ```

    （时间间隔）、

    ```
    start_date
    ```

    （开始时间）、

    ```
    end_date
    ```

    （结束时间）。

    

    示例：

    ```
    trigger='interval', seconds=5, start_date='2023-01-01 00:00:00'
    ```

  - `cron`

    ：按

    CRON 表达式规则执行

    （类似 Linux 的 crontab，支持复杂时间规则）。

    

    支持参数（部分）：

    - `minute`：分钟（0-59）

    - `hour`：小时（0-23）

    - `day`：日（1-31）

    - `month`：月（1-12）

    - ```
      day_of_week
      ```

      ：星期（0-6，0 = 周一，6 = 周日；或

      ```
      mon
      ```

      \-

      ```
      sun
      ```

      ）

      

      示例：

    - 每天 12:30 执行：`trigger='cron', hour=12, minute=30`

    - 每 15 分钟执行一次：`trigger='cron', minute='*/15'`

    - 每周一、三、五的 9 点执行：`trigger='cron', hour=9, day_of_week='mon,wed,fri'`

#### 3. 任务存储（Job Stores）

- **作用**：保存任务的定义和状态（如是否已执行、下次执行时间等）。

- 类型

  ：

  - **内存存储（默认）**：`MemoryJobStore`，任务仅保存在内存中，服务重启后丢失（适合开发或临时任务）。

  - 持久化存储

    ：任务存储在外部介质（如数据库），服务重启后任务不丢失（适合生产环境）。

    常用：

    ```
    SQLAlchemyJobStore
    ```

    （支持 MySQL、PostgreSQL、SQLite 等）、

    ```
    MongoDBJobStore
    ```

    

    ```python
from apscheduler.jobstores.sqlalchemy import SQLAlchemyJobStore
    scheduler.add_jobstore(SQLAlchemyJobStore(url='sqlite:///jobs.db'))  # 任务存到jobs.db文件
```
    

#### 4. 执行器（Executors）

- **作用**：负责实际 “执行任务”，管理任务运行的线程或进程。

- 常用类型

  ：

  - ```
    ThreadPoolExecutor
    ```

    ：通过线程池执行任务（默认，适合 IO 密集型任务，如网络请求、数据库操作）。

    

    示例：

    ```
    executors={'default': ThreadPoolExecutor(20)}
    ```

    （最多 20 个线程）。

  - ```
    ProcessPoolExecutor
    ```

    ：通过进程池执行任务（适合 CPU 密集型任务，如数据计算，避免 GIL 锁限制）。

    示例：

    ```
executors={'process_pool': ProcessPoolExecutor(5)}
    ```
    
    （最多 5 个进程）。

### 核心功能特点

1. **灵活的触发规则**：支持一次性、固定间隔、CRON 表达式等多种时间规则，满足几乎所有定时场景。
2. **任务管理便捷**：可动态添加、删除、修改、暂停、恢复任务（通过任务 ID 操作）。
3. **多执行模式**：支持线程或进程执行任务，适配不同类型的任务（IO 密集 / CPU 密集）。
4. **持久化支持**：任务可存储到数据库，服务重启后不丢失，适合生产环境。
5. **轻量易集成**：无需依赖复杂组件，可无缝集成到 FastAPI、Flask、Django 等 Web 框架，或独立脚本中。

### 基本使用流程

1. **初始化调度器**：选择合适的调度器类型，配置任务存储和执行器。
2. **定义任务函数**：编写需要定时执行的函数（可带参数）。
3. **添加任务到调度器**：指定任务函数、触发器规则、任务 ID 等。
4. **启动调度器**：开始监听并执行任务。
5. **（可选）管理任务**：动态修改、删除任务等。

### 适用场景

- 定时任务：如每天凌晨备份数据库、每周生成报表。

- 周期性任务：如每 5 分钟检查服务状态、每小时爬取数据。

- 延迟执行任务：如 10 分钟后发送提醒消息。

- Web 应用中的后台任务：如 FastAPI/Flask 服务中定时清理缓存、同步数据。

  

安装 

~~~
pip3 install  apscheduler
~~~

使用

~~~python
from fastapi import FastAPI
from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime
import time

# 1. 初始化FastAPI应用
app = FastAPI()

# 2. 初始化APScheduler调度器（使用后台线程执行任务）
scheduler = BackgroundScheduler()


# 3. 定义定时任务函数（示例：打印当前时间）
def print_current_time():
    imglist = r.lrange('imglist',0,10)
    for i in imglist:
       mes = badiapi.imge(i)
       websocket.send(mes)
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"定时任务执行：当前时间 {current_time}")


def heavy_task():
    """示例：耗时任务（演示调度器的异步执行）"""
    print("开始执行耗时任务...")
    time.sleep(3)  # 模拟耗时操作
    print("耗时任务执行完成")


# 4. 向调度器添加任务（配置触发规则）
def add_jobs():
    # 任务1：每隔5秒执行一次（interval触发）
    scheduler.add_job(
        func=print_current_time,
        trigger="interval",  # 间隔触发
        seconds=1,  # 间隔5秒
        id="time_printer"  # 任务唯一ID（用于后续操作，如删除）
    )

    # 任务2：每天12:30执行（cron触发，类似Linux的crontab）
    scheduler.add_job(
        func=heavy_task,
        trigger="cron",  # CRON表达式触发
        hour=12,
        minute=30,
        id="daily_task"
    )

    # 任务3：在特定时间执行一次（date触发）
    # scheduler.add_job(
    #     func=print_current_time,
    #     trigger="date",  # 特定时间触发
    #     run_date=datetime(2025, 12, 31, 23, 59, 59),  # 2025年12月31日23:59:59
    #     id="specific_time_task"
    # )


# 5. 利用FastAPI生命周期事件管理调度器
@app.on_event("startup")
def startup_event():
    """应用启动时，启动调度器并添加任务"""
    add_jobs()
    scheduler.start()
    print("调度器已启动")


@app.on_event("shutdown")
def shutdown_event():
    """应用关闭时，关闭调度器"""
    scheduler.shutdown()
    print("调度器已关闭")


# 测试接口（可选）
@app.get("/")
def read_root():
    return {"message": "FastAPI定时任务示例运行中"}
import uvicorn

if __name__ == '__main__':
    
    uvicorn.run("t:app", host="127.0.0.1", port=8001, reload=True)
~~~

1.安装

~~~
celery（异步、定时、延时）是一个异步任务框架，没有队列。redis,rabbitmq

task  产生任务     
beat  定时任务配制
broker  任务调用器，将任务放入队列queue
worker  监听队列变化，执行任务
backend  将任务结果存入到结果队列中

任务丢失：lrange查询 ask应答机制
任务重复消费：把执行完的放到存入队列，执行的时候查询队列是否存在，如果存在就不执行
~~~

~~~
pip uninstall celery
pip intall -U celery
~~~

2.在settings中配制

~~~python
# Celery配置
# from kombu import Exchange, Queue
# 设置任务接受的类型，默认是{'json'}
CELERY_ACCEPT_CONTENT = ['application/json']
# 设置task任务序列列化为json
CELERY_TASK_SERIALIZER = 'json'
# 请任务接受后存储时的类型
CELERY_RESULT_SERIALIZER = 'json'
# 时间格式化为中国时间
CELERY_TIMEZONE = 'Asia/Shanghai'
# 是否使用UTC时间
CELERY_ENABLE_UTC = False
# 指定borker为redis 如果指定rabbitmq CELERY_BROKER_URL = 'amqp://guest:guest@localhost:5672//'
CELERY_BROKER_URL = 'redis://127.0.0.1:6379/0'
# 指定存储结果的地方，支持使用rpc、数据库、redis等等，具体可参考文档 # CELERY_RESULT_BACKEND = 'db+mysql://scott:tiger@localhost/foo' # mysql 作为后端数据库
CELERY_RESULT_BACKEND = 'redis://127.0.0.1:6379/1'
# 设置任务过期时间 默认是一天，为None或0 表示永不过期
CELERY_TASK_RESULT_EXPIRES = 60 * 60 * 24
# 设置worker并发数，默认是cpu核心数
# CELERYD_CONCURRENCY = 12
# 设置每个worker最大任务数
CELERYD_MAX_TASKS_PER_CHILD = 100


# 指定任务的位置
CELERY_IMPORTS = (
    'base.tasks',
)
# 使用beat启动Celery定时任务
# schedule时间的具体设定参考：https://docs.celeryproject.org/en/stable/userguide/periodic-tasks.html
CELERYBEAT_SCHEDULE = {
    'add-cardmes-1-seconds': {
        'task': 'base.tasks.bdcardmes',
        'schedule': 1,
        #'args': ('hello', )
    },
}

~~~

在settings同级目录下新celery.py

~~~python
# from __future__ import absolute_import, unicode_literals
import os
from celery import Celery, platforms



os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mall.settings')
app = Celery('mall',broker='redis://127.0.0.1:6379/1',  # 任务存放的地方 
             backend='redis://127.0.0.1:6379/15')

app.config_from_object('django.conf:settings')

app.autodiscover_tasks()

platforms.C_FORCE_ROOT = True


~~~

在settings同级目录__init__.py中

~~~python
# from __future__ import absolute_import, unicode_literals

# This will make sure the app is always imported when
# Django starts so that shared_task will use this app.
from .celery import app as celery_app

__all__ = ('celery_app',)

~~~

在项目目录下创建base文件夹，在base下新建tasks.py文件

~~~python
# from __future__ import absolute_import, unicode_literals
from celery import shared_task
import time

@shared_task
def cheduler_task(name):
   end = int(time.time())-600
   olist = r.sorted_times(key,0,end)
   for i in olist:
      res = alipay.query_pay(i.decode())
      requests
      content = res.text
      #更新订单更新用户余额
      
@shared_task  
def bdcardmes():
   #从redis list中获取10条信息
   #调用百度api接口
   #将结果存入redis
    blist = r.list_lrange('baiduurllist',0,10)
    if blist:
        for i in blist:
            picurl = i.decode()
            #调用百度api接口
            mes = bdapi.fontmessage(picurl)
            #存入redis {"name":"zs","code":"234234"}
            r.set_str(picurl,json.dumps(mes))
            r.list_del('baiduurllist',picurl)
            
    print("调用百度api接口")
   

~~~

启动任务

~~~
启动worker
celery -A mypro  worker -l info

windows下启动 worker
celery -A mall  worker -l info -P eventlet 

启动定时beat
celery -A mypro beat -l info 
~~~

实名认证优化流程

~~~
1.上传图片获取url
2.调用接口，参数为url
3.在接口中获取url,调用redis的lpush('bdimglist',url)
4.在tasks.py中写一个方法
  count = myredis.len('bdimglist')
  if count>0:
  	imglist = lrange('bdimglist',0,3)#['hthtp://com/1.jpg','2.jpg','']
  	for i in imglist:
  	    mes=bdapi.getmes(i)
  	    send_mail()
~~~

人脸识别

~~~vue
<template>
  <div>
    <h2>人脸注册</h2>
    <input v-model="username" placeholder="请输入用户名" />
    <button @click="captureAndRegister">注册</button>
    <video ref="video" autoplay style="display: none;"></video>
    <canvas ref="canvas" style="display: none;"></canvas>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, onBeforeUnmount } from 'vue';
import axios from 'axios';

// 存储用户名
const username = ref('');
// 视频元素引用
const video = ref<HTMLVideoElement | null>(null);
// 画布元素引用
const canvas = ref<HTMLCanvasElement | null>(null);

// 当组件挂载时，初始化摄像头获取视频流
onMounted(() => {
  initCamera();
});

// 当组件卸载前，关闭摄像头视频流
onBeforeUnmount(() => {
  stopCamera();
});

// 初始化摄像头，获取视频流
const initCamera = async () => {
  try {
    const stream = await navigator.mediaDevices.getUserMedia({ video: true });
    video.value!.srcObject = stream;
    video.value!.play();
  } catch (error) {
    console.error('初始化摄像头出错：', error);
  }
};

// 停止摄像头视频流
const stopCamera = () => {
  if (video.value && video.value.srcObject) {
    const tracks = (video.value.srcObject as MediaStream).getTracks();
    tracks.forEach((track) => track.stop());
  }
};

// 捕获人脸图像并进行注册操作
const captureAndRegister = async () => {
  try {
    // 等待视频流稳定，可根据实际情况调整等待时间
    await new Promise((resolve) => setTimeout(resolve, 1000));

    canvas.value!.width = video.value!.videoWidth;
    canvas.value!.height = video.value!.videoHeight;
    const ctx = canvas.value!.getContext('2d');
    if (ctx) {
      ctx.drawImage(video.value!, 0, 0, canvas.value!.width, canvas.value!.height);
      const imageData = canvas.value!.toDataURL('image/jpeg');

      const base64Data = imageData.split(',')[1];
      const formdata = new FormData()
      formdata.append('file',base64Data)
      //调用阿里去上传到阿里去
      //在用户表中添加一个字段，把注册图片保存到表中
      const response = await axios.post('http://localhost:8000/api/register/', formdata);

      if (response.data.success) {
        alert('注册成功！');
      } else {
        alert('注册失败：' + response.data.error_msg);
      }
    }
  } catch (error) {
    console.error('人脸注册出错：', error);
  } finally {
    stopCamera();
  }
};
</script>
~~~

```python
from django.shortcuts import render, redirect
from django.http import HttpResponse
from.forms import FileUploadForm
import os

def upload_file(request):
    if request.method == 'POST':
        form = FileUploadForm(request.POST, request.FILES)
        if form.is_valid():
            uploaded_file = request.FILES['file']
            # 获取文件的原始名称
            file_name = uploaded_file.name
            # 构建保存文件的路径，这里保存到static目录下的一个子目录，例如'uploads'
            save_path = os.path.join(settings.STATIC_ROOT, 'uploads', file_name)
            # 创建保存文件的目录（如果不存在）
            os.makedirs(os.path.dirname(save_path), exist_ok=True)
            with open(save_path, 'wb') as destination:
                for chunk in uploaded_file.chunks():
                    destination.write(chunk)
            return HttpResponse(f"文件 {file_name} 已成功保存到 {save_path}")
    else:
        form = FileUploadForm()

    return render(request, 'upload.html', {'form': form})
```