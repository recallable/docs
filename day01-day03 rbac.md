1. 权限管理

   ~~~
acl基于用户的权限管理
   rbac基于角色的权限管理 
  rbac0
     rbac1
  rbac2
     rbac3
abac基于属性的权限管理 
   ~~~

   

2. acl基于用户的权限管理

   1财务报销

   ​      2费用付款

   ​     3 退款

   4员工部门

   ​       5员工列表

   ，。。。

   ~~~
   资源表
   id  资源名称  url      pid
   1    用户管理           0
   2    普通用户   /users  1
   3    内容管理           0
   4    视频管理   /video  3
   
   
   用户表
   id  用户名  密码   手机号
   1   admin1
   2   admin2
   
   用户资源表
   用户id  资源id
   1         2
   2         4
   
   ~~~

3. rbac基于角色的权限

   ~~~
   资源表
   id  资源名称  url      pid
   1    用户管理           0
   2    普通用户   /users  1
   3    内容管理           0
   4    视频管理   /video  3
   
   角色表
   id  名称
   1   主任
   2   项目经理 
   3    编辑
   4    运营
   
   
   用户表
   id  用户名  密码   手机号   角色id
   1   admin1                 1
   2   admin2                 1
   
   角色资源表
   角色id  资源id
   1         2
   2         4
   ~~~

4. abac基于属性的权限管理

   ~~~
   查看服务器资源接口 
   p5以上的程序员在北京地址访问
   ~~~

5. 后台管理系统

![image-20241120093238655](images/image-20241120093238655.png)

![image-20250623153523014](images/image-20250623153523014.png)

实现流程

1.创建rabc四张表，加一些测试数据
资源表
id  资源名  跳转url  pid

角色表
id  名称

用户表
id  手机号  。。。。  角色id

角色资源表
角色id  资源id

~~~python
from django.db import models

# Create your models here.

from django.db import models

class Resource(models.Model):
    name = models.CharField('资源名', max_length=100)
    url = models.CharField('跳转URL', max_length=200)
    parent = models.ForeignKey(
        'self', 
        on_delete=models.CASCADE, 
        verbose_name='上级资源',
        null=True, 
        blank=True,
        related_name='children'
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = '资源'
        verbose_name_plural = '资源表'

class Role(models.Model):
    name = models.CharField('名称', max_length=50)
    resources = models.ManyToManyField(
        Resource, 
        through='RoleResource',
        verbose_name='关联资源',
        related_name='roles'
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = '角色'
        verbose_name_plural = '角色表'

class Ausers(models.Model):
    phone = models.CharField('手机号', max_length=20, unique=True)
    role = models.ForeignKey(
        Role, 
        on_delete=models.SET_NULL, 
        verbose_name='角色',
        null=True, 
        blank=True,
        related_name='ausers'
    )

    def __str__(self):
        return self.phone

    class Meta:
        verbose_name = '用户'
        verbose_name_plural = '用户表'

class RoleResource(models.Model):
    role = models.ForeignKey(Role, on_delete=models.CASCADE, verbose_name='角色')
    resource = models.ForeignKey(Resource, on_delete=models.CASCADE, verbose_name='资源')

    def __str__(self):
        return f'{self.role.name} - {self.resource.name}'

    class Meta:
        verbose_name = '角色资源关联'
        verbose_name_plural = '角色资源表'
        unique_together = ('role', 'resource')
~~~

2.添加测试数据

~~~
insert into resource  values(0,'用户管理',0),(0,'资源管理',1),(0,'角色管理',1),(0,'用户管理',1);

~~~

3.接口文档

(1)获取图片验证码

地址：/imagecode/

方式:GET

参数：{"uuid":''}

响应：图片流

(2)发送短信

地址：/sendmobile/

方式:post

参数：{"uuid":'','mobile':'',}

响应：{"code":200}

(3)登录接口

地址：/login/

方式:post

参数：{"code":'','mobile':'',}

响应：{"code":200,'token':'',"userid":'','mlist':''}

4.接口实现

（1）生成图片验证码

在tools下新建一个文件captcha.py

~~~
import random
from PIL import Image, ImageDraw, ImageFont
import io

class Captcha:
    def __init__(self, width=120, height=40, length=4):
        self.width = width
        self.height = height
        self.length = length
        self.font = ImageFont.load_default()  # 使用默认字体，可替换为自定义字体
        self.chars = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'  # 排除易混淆字符

    def generate_code(self):
        """生成随机验证码字符串"""
        return ''.join(random.sample(self.chars, self.length))

    def generate_image(self, code):
        """生成验证码图片"""
        # 创建画布
        image = Image.new('RGB', (self.width, self.height), self._get_random_color(200, 250))
        draw = ImageDraw.Draw(image)
        
        # 添加噪点
        self._add_noise(draw)
        
        # 添加干扰线
        self._add_lines(draw)
        
        # 绘制验证码字符
        for i, char in enumerate(code):
            draw.text(
                (10 + i * (self.width - 20) / self.length, 10),
                char,
                font=self.font,
                fill=self._get_random_color(10, 100)
            )
        
        return image

    def _get_random_color(self, min_val, max_val):
        """生成随机颜色"""
        return (
            random.randint(min_val, max_val),
            random.randint(min_val, max_val),
            random.randint(min_val, max_val)
        )

    def _add_noise(self, draw):
        """添加噪点"""
        for _ in range(random.randint(100, 200)):
            draw.point(
                (random.randint(0, self.width), random.randint(0, self.height)),
                fill=self._get_random_color(60, 120)
            )

    def _add_lines(self, draw):
        """添加干扰线"""
        for _ in range(random.randint(2, 4)):
            x1 = random.randint(0, self.width)
            y1 = random.randint(0, self.height)
            x2 = random.randint(0, self.width)
            y2 = random.randint(0, self.height)
            draw.line(
                [(x1, y1), (x2, y2)],
                fill=self._get_random_color(80, 180),
                width=1
            )

    def get_captcha(self):
        """获取验证码和图片二进制数据"""
        code = self.generate_code()
        image = self.generate_image(code)
        
        # 将图片转换为二进制流
        buffer = io.BytesIO()
        image.save(buffer, 'PNG')
        buffer.seek(0)
        
        return code, buffer
~~~

写一个生成的接口，并配制路由

~~~
from django.http import HttpResponse, JsonResponse
from django.views import View
from django.shortcuts import render
from django.core.cache import cache  # 使用 Django 缓存存储验证码
import uuid
import time

# 导入上面的验证码生成类
from .captcha import Captcha

class CaptchaView(View):
    """生成验证码视图"""
    def get(self, request):
        # 创建验证码实例
        captcha = Captcha(width=120, height=40, length=4)
        
        # 生成验证码和图片
        code, buffer = captcha.get_captcha()
        
        # 生成唯一标识并存储到缓存（有效期 2 分钟）
        captcha_key = str(uuid.uuid4())
        # cache.set(f'captcha_{captcha_key}', code.lower(), 120)
        #用redis存储验证码
        
        # 返回图片响应，同时将验证码标识通过 Cookie 传递
        response = HttpResponse(buffer, content_type='image/png')
        # response.set_cookie('captcha_key', captcha_key)
        return response
~~~

发送短信接口

登录接口

~~~
session:在服务器上生成一个文件，把用户信息放到文件中，jsessionid文件名，jsessionid返回给客户端，存入cookie,以后每次请求携带jsessionid。

token：生成一个唯一的串，写入mysql

jwt：json web token
三部分构成  头部（指定加密方式），载和（用户信息），签名
加密：base64(头部).base64(载和).hash256(base64(头部).base64(载和),"")
验证：hash256(base64(头部).base64(载和),"盐")生成新的签名，对比传递签名

~~~

5.页面联调

6.中间件判断是否有权限操作

~~~

~~~

7.遇到哪些问题？

token过期的问题(7天)，刷新token

~~~
登录成功的返回token,retoken(过期时间大于token)
vue写setInterval写一个定时每24小时执行一次
setInterval(()=>{ axios.post('retoken/',data={"retoken":retoken}) }, 3000);
django写一个接口retoken/
retoken= request.data['retoken']
playload = myjwt.decode(retoken)
playload['exp']=int(time.time())+1000
token=myjwt.encode(playload)
~~~

用户主动退出，别人用他的账号操作

~~~
class Logout():
   def post(self,request):
       token = 
       payload=
       r.set_str(token,token,payload[exp]-int(time.time()))
       
 中间件
 token = r.get_str(token)
 if token:
    return JsonResponse({"mes":"用户已经退出，无权访问"})
~~~

多端登录（替换、同时支持）

~~~
登录成功后
手机上：userid   token   logtime  设备id  0
ipad: userid   token   logtime  有效    0
userid   token   logtime  设备id  1
~~~

用户正在登录着，管理理修改权限怎么办

~~~
login登录接口中，把权限列表放入redis中
缓存和数据库信息一致性，延时双删策略
管理角色配制资源，把roleid对应的缓存删除，把新的资源写入mysql，把roleid对应的缓存删除
~~~

3.写一个vue的登录页面，手机号登录，图片验证码联调

4.面试话术

~~~

~~~



添加资源

![image-20241120094025987](images/image-20241120094025987.png)

![image-20241120093447151](images/image-20241120093447151.png)

![image-20241120094200553](images/image-20241120094200553.png)

![image-20241120094215420](images/image-20241120094215420.png)

![image-20241120094243235](images/image-20241120094243235.png)

![image-20241120093622396](images/image-20241120093622396.png)

rbac0基于角色的权限管理 

~~~
资源表
角色表
用户表
角色资源表
~~~

rbac1角色的继承

~~~python
资源表

角色表
id  资源名称   pid
1   基础角色1   0
2   基础角色2   0
3   项目经理    1
3   就业指导    1

用户表

角色资源表
角色id   资源id
1          1
1          2
3          4

~~~

1.添加用户选择角色时，Roles.objects.filter(pid__gt=0).all()

2.添加角色，输入角色名称，加一个下拉列表选择继续的角色Roles.objects.filter(pid=0).all()

3.登录成功后获取资源 Tusers.role.resouce()  合并   Tusers.role.pid.resource()

rbac2资源的互斥

~~~
比赛系统
考试系统
1我要判卷
2我要考试
~~~

1.新建一张互斥表

~~~
资源1   资源2
1        2
3        4
5        6

~~~

2.在角色配制资源的检测是否存在互斥，如果存在提醒管理员不能进行操作

~~~
Tusers.role.resouce()  合并   Tusers.role.pid.resource()
#用户要配制的资源
idlist = [1,2,3,4,5,6]
data = 互斥表.objects.filter(资源1__in=idlist).first()
#互斥资源
tlist=[]
for i in data:
   tlist.append(i.资源2)
   
idlist和tlist取交集

intersection = list(set(idlist) & set(tlist))
print(intersection)  # 输出: [2, 3]
if len(intersection)>0:
   return 不能进行操作
~~~



用户操作

~~~
admin_user表
id  username password  roleid

roles表
id  name  resource

resource表

1.用户登录，输入用户名密码-》查询admin_user表，验证如果通过获取roleid
adminuser.role.resource()
   
社区活动
出入记录
list1=[{"id":5,'name':'社区活动','url':'/res','pid':1,'pname':'内容管理'},{"id":6,'name':'出入记录','pid':2,'pname':'门禁管理'},{"id":7,'name':'社区公告','pid':1,'pname':'内容管理'}]

数据结构重组
list2=[{"id":1,'name':'内容管理','son':[{"id":5,'name':'社区活动'},{"id":7,'name':'社区公告'}]}]

内容管理
   社区活动
   社区公告
门禁管理
   出入记录
~~~

数据转换代码

~~~python
def xtree(list1):
	# 用于存储父节点及其子节点的映射
  parent_mapping = {}
  urllist=[]

  # 遍历 list1 构建映射
  for item in list1:
      urllist.append(item['url'])
      pid = item['pid']
      pname = item['pname']
      
      # 如果父节点还未在映射中
      if pid not in parent_mapping:
          parent_mapping[pid] = {
              'id': pid,
              'name': pname,
              'son': []
          }
      # 提取子节点信息
      son_item = {
          'id': item['id'],
          'name': item['name']
      }
      # 将子节点添加到对应的父节点的 son 列表中
      parent_mapping[pid]['son'].append(son_item)

  # 将映射中的数据转换为列表
  list2 = list(parent_mapping.values())
return list2,urlist

class Login():
   def post():
      list1=[]
      list2,urlist=xtree(list1)
      return Response({"code":200,'mlist':list2,'pagelist':urlist})
~~~

vue登录成功返回权限列表，存入localStorage中

~~~
localStorage.setItem('mlist',JSON.stringfiy(res.data))
~~~

Vue left组件，获取信息展示

优化

~~~vue
1.加白名单过滤
router.beforeEach((to, from, next) => {
    var reslist = ['/login', '/register', '/home']
    if (reslist.indexOf(to.path) == -1) {
        var token = localStorage.getItem('token')
        token = 123
        if (token) {
            //验证是否在权限列表中
            var menulist = localStorage.getItem('mpromition')
            if (menulist) {
                var mlist = JSON.parse(menulist)
                if (mlist.indexOf(to.path) >= 0) {
                    next()
                } else {
                    alert("无权访问此页面")
                    next({ "name": 'Login' })
                }
            } else {
                alert("无权访问")
            }

        } else {
            next({ "name": 'Login' })
        }
    }
    next()
})

2.接口加验证
~~~

接口加验证

~~~python
1.新建一张表，资源对应的接口
resid  接口地址
5       /resourceManage
7       /users
登录接口
interlist =表.objecst.filter(resid__in=(5,7)).all()
存入redis,key:roleid,value:interlist

from django.utils.deprecation import MiddlewareMixin

class LoginPromition(MiddlewareMixin):
    def proccess_request(self,request):
        #定义一个白名单
        wlist =["/mobilecode/","/register/","/login/","/retoken"]
        url=request.path
       
        if url not in wlist:
            #从头部获取token，验证token是否被修改，是否过期，是否退出，是否有权限操作
            try:
                token = request.headers.get('Authorization')
                data =mjwt.jwt_decode(token)
                now = int(time.time())
                if now >data['exp']:
                    return JsonResponse({"code":402,"message":"token过期"})
                #验证用户是否已经退出
                value =r.get_str(token)
                if value:
                    return JsonResponse({"code":401,"message":"用户已经退出，非法操作"})
                 #是否有权限操作接口
                 #根据token解析roleid
                 #从redis中获取此roleid对应的资源列表
                 #判断列表是否为空，如果为空查询mysql,存入redis
                 #判断 url是否在资源列表
            except:
                return JsonResponse({"code":401,"message":"操作异常"})


~~~





权限认证

1.页面安全的问题

~~~
router.beforeEach(to,from,next),判断to.path是否在允许的列表中，如果存在访问，不存在提示无权限操作。
 (1)登录接口中 token,menulist,pomitionlist=['/users','/'],返回，vue存在localStorage中
 (2)router.beforeEach(to,from,next)
     wlist=['/login','/register']
     #判断是否在wlist中，如果在直接调用next()
     #如果不存在，判断是否有token，
     #判断是否在权限列表
~~~

 2.接口安全问题

~~~
在自定义中间件中判断是否有权限操作，token是否被修改，是否过期，是否退出，是否有权限操作（查询redis，是否有数据，如果有数据验证。如果redis没有数据，查询mysql更新redis）
登录成功正在操作，管理员修改的此角色的资源，如何保持一致性。修改删除角色对应的资源

登录成功后获取到接口权限，存入redis中，key:roleid,value:接口权限列表
接口表
名称          url            请求方式
用户添加接口   /usermanage     post

接口权限表
角色id   接口id
~~~

角色的继承

~~~
100个资源  
5个角色  
如果有30个是全公司人都有的

id  name     pid
1   基础角色1  0
2    老师     null
3    学生     1
~~~

修改流程

~~~
1.在角色表中加一个字段pid
2.添加角色的页面，原来输入角色名，加一个下拉列表  不继承、基础角色1（pid=0）
3.给用户配制角色，添加用户的时候选择角色，读取加条件（pid!=0）
4.登录的时候读取用户角色 user.roleid.resource()  user.roleid.pid.resource()合并
~~~

资源的互斥

~~~
互斥表
资源1   资源2
 1         2
 
角色配制资源的时候验证是否存在互斥，如果互斥提示不能配制
（1）角色配制资源点击提交，获取到资源列表，查询互斥表  res1__in=获取到资源列表。资源2，用资源2和获取到资源列表取交集，如果有交集说明互斥

~~~

实现

![image-20241122135543873](/Users/hanxiaobai/Library/Application Support/typora-user-images/image-20241122135543873.png)

~~~
1.添加一张互斥表，有两个字段，资源id
2.添加一个功能，添加互斥，写入互斥表
3.角色配制资源
获取资源id，查询互斥表（res1, res2）
data=互斥表.objects.filter(res1__in=reslist).all()
res2list=[]
for i in data:
	res2list.append(i.res2)

资源列表和res2list有没有交集，如果有代表有互斥
~~~

1. 位运算优化

   ~~~
   |配制权限
   &查询权限
   ^删除权限
   
   用户表
   id  name  roleid
   
   角色表
   id name    pid  pomition
   1  基础角色  0       3
   1   财务     1      14
   
   资源表
   id   name  url  pid      promtion
   1    用户         0
        服务         0
        商品              
        运营
        交易
    7    全部用户        1          1 0b1         
    8    标签管理        1          2(0b10)
    9    考试管理        1          4(0b100)
    10    开始考试       9           8 1000
    11     评分         9           16  10000
   ~~~

   具体实现

   ~~~
   1.在资源表中添加一个字段，权限值（以十进制存，二进制），查询 max(promtion)  判断如果为0，当前这一条权限值为1，如果大于*2
   2.在角色表中加一个字段，权限值
     角色配制资源，获取所有资源 | 操作  1 | 2 | 4  = 7 
     
   3.用户登录成功后，获取角色对应的资源
   res = 查询所有的资源（pid>0）
   number = 查询角色表中promtion 
   定义可用的资源列表 list=[{}]
   for i in res:
      if (i.promtion & number) >0:
        list.append({"id":,"name":,"url":"","pid":i.pid,'pname':i.pid.name})
   ~~~

2. 权限管理

   用户已经登录完正在操作，管理修改角色的资源

   vue页面，我是员工，领导审批地址vue页面

5.给角色配制资源

~~~
管理员     删除  资源配制
编辑       删除  资源配制
~~~

rbac优化,位运算优化

|配制权限

&对比权限

^删除权限

~~~
0b1  0b10   0b100  0b1000  0b10000
1     2      4       8      16


用户表

角色表
id  name     pid  promition
1    基础角色   0      3 
1    财务      1      12


资源表
id  name          pid url   promition
1    权限管理       0            0
2    用户管理      1             1
5    角色管理       1            2
6    角色管理。。    1            4
                                8
~~~

2.添加资源

~~~
接口中获取到的参数  name  pid  url
判断 if  pid==0:
        promition = 0
    else:
         max = select max(promition) from 表名 
         if max ==0:
            promition=1
         else:
             promition=max * 2
            

~~~

3.角色配制资源

~~~python
查询资源，显示资源列表，name  promition
promitionlist = [1,2,4]
角色配制资源的接口： 角色id，promitionlist
promition = 0
for i in promitionlist:
   promition= promition | i
 roles = Roles.objects.filter(id=roleid).first()
 roleres = promition ^ roles.pid.promition
 Roles.objects.filter(id=roleid).update(promition=roleres)

~~~

4.查询角色对应的资源列表

~~~
roleid = 1
roles = Roles.objects.filter(id=roleid).first()
rolepromtion = roles.promition  |  roles.pid.promition

resource = Resource.objects.filter(pid__gt=0).first()
userpromtion = []
for i in resource:
    if rolepromtion & resource.promition>0:
        			userpromtion.append({"id":i.id,'name':i.name,'url':i.url,'pid':i.pid,'pname':i.pid.name})
~~~





