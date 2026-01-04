### 订单业务场景

~~~
1.并发访问量大（队列rabbitmq）
2.秒杀超卖（setnx）
3.库存（锁：悲观锁、乐观锁、本地锁、分步式锁）
4.接口幂等性（新增）
6.生成订单一定时间内没有支付（锁定）
5.分表
~~~

### 2.秒杀超卖（setnx）

~~~
单独服务器
用户分层（A|B|C）
缓存预热  setnx(1001,10)
setnx.incre(1001,3)
~~~

### 3.库存（锁：悲观锁、乐观锁、本地锁、分步式锁）

悲观锁

~~~
实体锁，在数据库上加锁，innodb行级锁
select id,store from goods where id=3 for update;
Goods.objects.filter().select_for_update()
~~~

乐观锁(单体应用)对比

~~~
查询库存  store=3
写入订单表的时候，二次查询store，如果相同就代表中间没人操作
~~~

本地锁(单体)

~~~
threading.lock()
with threading.lock():
     #查询
     #生成订单
~~~

分步锁

~~~
if  r.incre(1,3):
~~~

### 接口幂等性操作

~~~python
if r.setnx('orders'+userid,1):
    ....
    r.del('orders'+userid)
~~~

### 半小时末支付订单处理

~~~python
celery定时任务、异步任务、延时任务
1.生成订单的时候加延时任务，传入订单号，延时时间（半小时）
2.在延时任务中查询订单的状态，如果已经支付不处理，如果没支付把订单改为失败，恢复库存
~~~

### 分表

~~~
mysql单表超过500万条性能下降，分表，分库，分区
~~~

水平分表、垂直分表

垂直分表

~~~
将一个表分成2-3个表，每个表中的列不相同，用id一对一关联，用户表  

user
id name password  score

userinfo

userid    ....
~~~

### 水平分表

~~~
将一个表中的数据分成无数个表存储，表的字段都一样，数据不一样
order1
order2
order3
....

union all 
union

~~~

### 水分分表策略

1.按月分：每个月的数据一张表

每个月数据均等，冷热数据分离

2.平均分：三张表，9条数据，每个表中3条

3.按业务分：订单表，用户下单的时候用用户id分配，1-1000订单表1，1001-2000订单表2中

### 2.分表遇到两个问题

1.如何写入表

2.唯一id的问题

~~~
orders0
id  添加日期   金额   用户   地址
1   
3

orders1
2
4

~~~

### 分表涉及id到唯一id的问题

~~~
uuid  
mysql  新建一张表 
redis  setnx  icre
~~~

雪花算法

~~~
64位二进制的串，转化成19位int类型，每秒生成百万个不重复的id

第一位  0
时间戳  41位（精确到毫秒级）
5位+5位  10 
  随机码  12
~~~

### 1.水平分表唯一id

在[分布式](https://so.csdn.net/so/search?q=分布式&spm=1001.2101.3001.7020)系统中生成唯一ID的方案有很多，常见的方式有以下几种

<img src="images/5.png">

### 2.雪花算法原理

雪花算法生成的ID是纯数字且有序的，最早是 Twitter 公司在其内部用于分布式环境下生成唯一 ID

<img src="images/6.png">

~~~
由首位无效符、时间戳差值，机器编码（由机器id和服务id组成），序号四部分组成。

首位无效位：第一个bit作为符号位，因为我们生成的都是正数，所以第一个bit统一都是0。
时间戳：占用41bit，精确到毫秒。41位最好可以表示2^41-1毫秒，转化成单位年为69年。
机器编码：占用10bit，其中高位5bit是数据中心ID，低位5bit是工作节点ID，最多可以容纳1024个节点。
序列号：占用12bit，每个节点每毫秒0开始不断累加，最多可以累加到4095，一共可以产生4096个ID。
注意，默认的雪花算法是 64 bit，具体的长度可以自行配置。

如果希望运行更久，增加时间戳的位数；如果需要支持更多节点部署，增加标识位长度；如果并发很高，增加序列号位数。

~~~

优缺点

~~~
时钟回拨
依赖服务器时间
单体：服务器时间出问题
分步式：（多台服务器）  服务器上时间不统一
生成id存入redis，新生成的和redis中对比，如果《=发生了时钟回拨，重新生成
设置最大重试3次，每次间隔2秒，paramikio连接，把服务器和上海时间同步

~~~



~~~shell
优点：

高性能高可用：生成时不依赖数据库，完全在内存中生成。
容量大：每秒钟能生成数百万自增ID。
ID自增：存入数据库中，索引效率高。

缺点：
雪花算法在单机系统上ID是递增的，但是在分布式系统多节点的情况下，所有节点的时钟并不能保证不完全同步，所以有可能会出现不是全局递增的情况。

会导致时钟回拨的问题
1.设置同步时间脚本
（1）vim autoSyncTime.sh
（2）脚本内容
#hwclock -w 系统时间同步到硬件时间,防止系统重启后时间还原
#crontab -l 查看当前用户的定时任务

ln -s /usr/share/zoneinfo/Asia/Shanghai /etc/localtime #修改时区为亚洲上海时区
if ! crontab -l |grep ntpdate &>/dev/null ; then
    (echo "* 1 * * * ntpdate ntp1.aliyun.com >/dev/null 2>&1";hwclock -w;crontab -l) |crontab 
fi

（3）保存运行脚本
chmod u+x autoSyncTime.sh
./AutoSyncTime.sh
或者
bash autoSyncTime.sh
~~~

时钟回拨的问题

~~~
1.写脚本同步服务器时间为上海时区
2.redis，把最后一次生成的放入redis缓存，新生成和redis缓存对比，比redis缓存中的小说明时钟回拨，调用脚本更新服务器时间，重新生成
~~~

安装和使用

~~~python
#首先安装库
pip3 install pysnowflake
#安装完成后，就可以在本地命令行启动snowflake服务
snowflake_start_server --worker=1

#生成唯一id
import snowflake.client
print(snowflake.client.get_guid())
#4589032814791368705
#解析成二进制
print(bin(4589032814791368705))
#0b11111110101111100001010000100000000100010000000010000000000001
#可以看到上文所述的第一位是标识符，此后是41位的时间戳，紧接着10位的节点标识码，最后12位的递增序列，从后面数12位是：000000000001，再数5位是：00010  这5位就是某个节点的存储标识，但是它目前是二进制，我们再将它转换为十进制
print(int('00010',2))
#2
~~~

~~~python
pip install paramiko
def update_linux_time(command):
  	#导入库
		import paramiko

    #创建一个sshclient对象

    ssh = paramiko.SSHClient()

    #允许连接不在know_host中的主机

    #ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    #连接主机

    ssh.connect(hostname="服务器ip",port=22,username="用户名",password="密码")

    #执行命令

    return ssh_in,ssh_out,ssh_error = ssh.exec_command(command)

  


def update_linux_time():
    #同步服务器时间
    pass

def getsnowcode():
    ncode = snowflake.client.get_guid()
    #从redis中查询，如果存在转成int和code对比
    code  = r.get('snowcode')
    if code:
        if int(ncode)<=int(code):
            number = r.get("number")
            if number:
               r.incre('number',1)
            else:
                r.setnx("number",1)
            if number >3:
                #执行脚本
                update_linux_time()
            
            return getsnowcode()
    #如果正确返回，如果发生回拨调用自己重新生成
    r.set('snowcode',ncode)
    return ncode

  
#创建三张表
orders0
orders1
orders2
orders3

表
总行数   表索引
1500     2

监听表的变化，统计总数，1500万调用sql脚本重新创建一张表，修改settings


class OrderView(APIView):
    def post(self,request):
        userid=1
        key = hash(userid)%settings.tount
        if key ==0:
           Orders0.objects.create(orderno=)
        elif:
          
        
  select * from orders where userid=1 union all select * from orders2 where  
~~~

查询问题

~~~
分表：收集
数据预处理
月分表：懒加载
1 2 3 。。。。
水平分：缓存、另外一张表
按业务分
~~~

5.点击加入购物车，用redis hash购物车实现，判断库存（悲观锁、乐观锁、分步式锁）

~~~
购物车
id userid  goodsid  count ischecked

redis hash对象
key           params    value
user1goods1     id        1
user1goods1     count      2
user1goods1     ischecked  1

user1goods2     id         2
user1goods2     count      1
user1goods2     ischecked  1

~~~

判断库存,并发访问（悲观锁、乐观锁、分步式锁、本地锁）

~~~
商品表
id  名称   价格  库存
1   asdf   10   5

~~~

悲观锁

~~~
在数据库上加物理锁，mysql innodb行级锁,性能低

select * from 表名  for update;
Goods.objects.filter().select_for_update()
~~~

乐观锁

~~~
性能较高，两次查询确定，不在数据库上加锁，不能完全解决并发的问题
加入购物车前查询库存  number = 10
#判断购买是否大于10，如果是返回，
#如果小于10，查询库存，用新查到的库存和上面查询的对比，如果一致就代码没人操作过，加入购物车
~~~

本地锁(单体应用)

~~~
threading.lock()
~~~

分步式锁（秒杀超卖问题，缓存预热）

~~~
setnx
~~~

<img src="images/13.png">

<img src="images/14.png">

<img src="images/15.png">

<img src="images/16.png">

<img src="images/17.png">

<img src="images/18.png">

~~~python
def  getcart(userid,types):
        keys = r.get_key("users"+str(userid)) #user1goods1  user1goods2  
        clist = []
        checkedlist=[]
        checkmoney=0
        tmoney = 0
        #hash_getall
        for i in keys:
            key = i.decode()
            #获取商品属性
            obj = r.hash_getall(key)
            dict = {}
            for k,v in obj.items():
                kk = k.decode()
                vv = v.decode()
                dict[kk] == vv
            #获取商品名称，价格
            goods = json.loads(r.str_get('detail'+str(dict['id'])))
            dict['name'] = goods['name']
            dict['price'] = goods['price']
            #总价格
            tmoney +=dict['price'] * dict['count']
            if dict['ischecked']  ==1:
                checkedlist.append(dict)
                checkmoney+=dict['price'] * dict['count']

        clist.append(dict)
        if types==2:
            return checkedlist,checkmoney
        return  clist,tmoney

import uuid

def  getuuid():
    uid =uuid.uuid1().hex
    r.set_str(uid,uid)
    return  uid

class CartsView(APIView):
    def post(self,request):
        #获取参数 userid  goodid  count
        userid = request.data['userid']
        goodid = request.data['goodid']
        count = request.data['count']
        #查询购物车中此用户是否已经添加过，如果添加过，数量更新，
        key = "users"+str(userid)+"good"+str(goodid)
        #如果没加过，加入
        goods = r.hash_getall(key)
        if goods:
            #查询数量
            c = r.hash_getone(key,'count')
            number = c.decode()+count
            r.hash_add(key,'count',number)
        else:
            r.hash_add(key,'id',goodid)
            r.hash_add(key,'count',count)
            r.hash_add(key,'ischeckd',1)
        return Response({"code":200})
    def get(self,request):
        userid = request.GET.get('userid')
        clist,tmoney=getcart(userid,1)
        ordertoken= getuuid()
        return Response({"code":200,'clist':clist,'tmoney':tmoney,'ordertoken':ordertoken})



import datetime
class OrdersView(APIView):
    def get(self,request):
        #获取参数userid
        userid=request.GET.get('userid')
        #查询购物车中已经选中的商品
        clist,tmoney=getcart(userid,2)
        #获取用户可用的优惠卷 ai每人选择一个  
        #创建  userid   优惠卷id  开始时间   结束时间   状态   满  减   名字  状态 
        now =datetime.datetime.now()
        #UserCoupon.objects.filter(userid=userid,status=2,stime__lte=now,etime__gte=now,man__lte=tmoney).orderby('-jian')
        # [{"id":1,"name":"满50减10"}]
        #返回信息
        return Response({"code":200})

    def post(self,request):
        #接口幂等性判断，保证只提交一次  生成唯一的串  setnx
        #方法1 userid =request.data['request']
        # if r.setnx('usersetnx'+str(userid),'1'):
        #方法2
        # ordertoken= request.data['ordertoken']
        # value =r.get_str(ordertoken)
        # if value:
        #     #删除
        # else:
        #     return  无权操作

        #事务处理
        #获取参数 userid  addressid  couponid  paytype  ordertoken
        #查询购物车
        #雪花算法生成订单号
        #生成订单,写入订单表和订单详情表
        #订单表  订单号  userid   生成日期  总金额  优惠金额   实际支付  地址  couponid  paytype  订单状态 
        #查询库存，
        #订单详情表   userid  订单号  goodsid   价格  数量   图片  
        #锁定库存，在商品表中库存 锁定库存，更新商品表中的锁定库存字段
        #更新优惠卷状态已经使用
        #返回订单号
~~~

