### 1.需求分析

~~~
1.手机号、用户名
jwt原理+rbac集成
短信安全问题：一分钟内只能发一次，一小时超过多少去把Ip加入到黑名单  zset  score 

2.三方登录
其他平台已经有账号了，现在的平台没有账号，通过授权获取到其他平台已经注册过的账号在本平台注册一次
~~~



![ec](llm/images/image-20241127083857537.png)

手机号登录流程

~~~
识别用户
识别权限

手机号登录：
1.短信安全，redis限制一分钟内发一次。图像验证码

流程
1.写一个vue页面，img显示图片验证码，手机号输入框，图片验证码输入框，发送短信
2.写一个生成图片验证码的接口
   封装一个生成图片验证码的类
     1.生成验证码数字
     2.生成图片流
   调用类中的方法，返回图片流和验证码
   把验证码存入redis，把图片流返回
   
3.用户输入验证码、手机号，点击发送，前后端re格式验证。
4.发送短信接口
   获取手机号、验证码，验证格式。
   从redis中获取验证码和用户输入的对比，如果不一致返回验证码错误
   验证一分钟内只能发一次（封装redis字符串方法，setex）
   调用短信接口发送（封装短信平台）
   存入redis,一分钟有效期（异步协程）
   
5.用户输入手机号验证码，点击登录
6.登录接口
    获取手机号、验证码，redis验证验证码通过后查询用户表
    是否存在，如果不存在写入用户表
    获取用户信息调用myjwt工具类生成token
    返回token\userid
 7.vue  localstorage中存储，vue interceptors.use拦截器，每次请求携带token
 8.服务器验证token
    1.每个接口写
    2.装饰器
    3.中间件（自定义）
    继承middewareMixin重写process_request
        1.定义白名单
        2.request.path获取到访问的接口，判断是否在白名单中
        3.如果不在从头部获取token
           解析token是否被修改
           token是否过期
           token是否退出
           是否有权限操作
           
 9.遇到的问题
 （1）jwt你设置了多少过期（3天），过期后是需要用户登录吗？
 （2）jwt服务器没有存储，当前用户已经退出，别人获取到他的token,token还在有效期内，能一直操作吗？
 （3）如何支持多端登录
 （4) 只能在一个设备上登录，如何实现替换  
~~~

用户权限认证

~~~
jwt:json web token

session:
客户端向服务端发送一个请求，携带用户名和密码，服务端验证通过后。jsessionid字符串，在服务器上生成一个文件，文件中的信息就是信息，文件名jsessionid。把jsessionid返回给客户端，localStorage中存储，以后每次请求在cookie中携带jsessionid，服务端去服务器上查询文件，如果存在从文件中获取用户信息，如果不存在没登录

token:
客户端向服务端发送一个请求，携带用户名和密码，服务端验证通过后。生成token(唯一的串)，存入mysql数据库


jwt:json web token,客户端自认证，服务端不存储，节约服务端性能
客户端向服务端发送一个请求，携带用户名和密码，服务端验证通过后。服务端调用 jwt模块生成token返回给客户端，localStorage中存储，以后每次请求在cookie中携带token。服务端解析token,用解析出来的和用户传递过来的对比

加密:base64(头部{"ausition":'hash256'}).base64(载和{"userid":'1','ext'}).hash256(base64(头部{"ausition":'hash256'}).base64(载和{"userid":'1','ext'}),'盐')

解密：三部分，用.切割获取到前两部，用头部指定的加密方式hash256（前两部分，‘盐’）生成新的第三分部，用新第三部分和带过来的对比，如果相同说明没问题
~~~

（1）jwt你设置了多少过期（3天），过期后是需要用户登录吗？

~~~
token  retoken自动续命
1.登录接口，返回userid,token,retoken(信息和token完全一样，过期时间多一小时)
data={'userid':1,'name':'','exp':int(time.time())+3600}
redata={'userid':1,'name':'','exp':int(time.time())+7200}
retoken = myjwt.encode(redata)
2.前端定时任务，setInterval(()=>{axios.post},1000)，头部携带retoken
3.写一个刷新token的接口
   获取retoken,解析retoken获取payload,用payload修改一下时间重新token,retoken
   retoken = request.data['retoken']
   payload = myjwt.decode(retoken)
   payload['exp']=int(time.time())+3600
   token = myjwt.encode(payload)
   payload['exp']=int(time.time())+7200
   retoken = myjwt.encode(payload)
   return  
 4.localstorage.setItem('token',token)
~~~

 （2）jwt服务器没有存储，当前用户已经退出，别人获取到他的token,token还在有效期内，能一直操作吗？

~~~
1.写一个退出接口，用户点击退出，传递userid，头部携带token
2.在退出接口中获取token，把token存入redis中字符串key,token,value:1,extime  ,time计算（从token中解析出过期时间-time.time()） r.setex(key,value,time),返回成功
3.在中间件中获取token，查询redis看是否存在，如果存在代表已经退出
~~~

 （3）如何支持多端登录
 （4) 只能在一个设备上登录，如何实现替换  

~~~
手机上
电脑上登录

登录记录表
用户id  token   登录时间                     设备类型    是否可用
1      23adsfdsf   2025-10-01 8：00：00       1          0
1      asd         2025-10-01 10:00           2         1

1.登录接口中把tok en存入redis
  redis.set("login1",token)
2.在中间件中判断

~~~

数据库字典

#### 用户表（users）

<table>
  <tr><td>字段名</td><td>字段类型</td><td>中文名</td><td>描述</td></tr>
  <tr><td>id</td><td>int</td><td>ID</td><td>主键自增</td></tr>
  <tr><td>mobile</td><td>char(11)</td><td>手机号</td><td>唯一</td></tr>
  <tr><td>username</td><td>char(50)</td><td>用户名</td><td>唯一</td></tr>
  <tr><td>passwd</td><td>char(200)</td><td>密码</td><td>加密</td></tr>
  <tr><td>types</td><td>char(11)</td><td>类型</td><td>1普通会员  2vip</td></tr>
</table>

接口文档

### 获取图片验证码

地址：http://localhost:8000/imagecode

请求方式：get

参数：{"uuid":''}

响应结果：图片流

### 发送短信

地址：http://localhost:8000/sms_code

请求方式：post

参数：{"uuid":'','mobile':''}

响应结果：{"code":200}

### 登录接口



### 验证码逻辑

1. 客户端发起GET连接请求，并随机生成UUID，绑定图片

>***UUID***：通用唯一识别码，Universally Unique Identifier
>目的是让分布式系统中的所有元素，都能有唯一的辨识信息，每个人都可以创建不与其它人冲突的***UUID***

2. 服务端生成**图片验证码**，图片存入内存并返回到客户端
3. 服务端存储原验证码字符串到***redis***或缓存中，设置过期时间为60s
4. 客户端表单填写验证码原值
5. 移出表单框时间触发异步**post**请求验证，访问时，图片**uuid**作为属性绑定到表单属性中，作为**post**提交的数据一部分
6. 服务端验证时通过**uuid**为**key**，表单值为**value**进行图片验证码校验

### 图片验证码保存方式

* 确定redis存储方式

图片验证码，由于其特殊性，每一位用户都不会长期使用同一个验证码

所以我们可以将其设置在redis中，并设置过期时间为**60s**，符合现有用户注册逻辑，当获取验证码时，同步将对应验证码存入redis，数据类型构造如下

```python
{
    uuid : verify_code 
}
# key对应的是每一个不同的注册用户，通过uuid进行区分
```

### 前端生成uuid

* 客户端计算uuid

```javascript
// 根据时间戳生成当前UUID值
generate_uuid(){
    var d = new Date().getTime();
    if(window.performance && typeof window.performance.now === "function"){
        d += performance.now(); //use high-precision timer if available
    }
    var uuid = 'xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx'.replace(/[xy]/g, function(c) {
        var r = (d + Math.random()*16)%16 | 0;
        d = Math.floor(d/16);
        return (c =='x' ? r : (r&0x3|0x8)).toString(16);
    });
    return uuid;
},
```

* 客户端绑定uuid请求图片验证码地址

```javascript
generate_image_code(){
    this.image_code_id = this.generate_uuid();
    // 设置页面中图片验证码img标签的id属性
    this.image_code_url = 'http://127.0.0.1:8000' + "/generate_image_code/" + this.image_code_id + "/";
    // 将uuid绑定值验证码图片的src属性中，浏览器会通过GET方式自动引入访问
},
```

* 图片可以绑定src路径为模版变量，默认为空，钩子函数中直接请求第一次图片验证码，同时给图片绑定点击时间，可以让图片支持在用户点击时切换图片验证码

```xml
<img :src="image_code_url" @click="generate_image_code" alt="图形验证码">
```

### 图片验证码生成

安装captcha模块，该模块可以帮助我们快速创建具有各种特性的验证码，如随机颜色等

```plain
pip install captcha
```

* 创建一些随机数`

```python
def random_code(key=4):
    # a-z的范围字符
    str_a_z = [chr(num) for num in range(97, 122)]
    # A-Z的范围字符
    str_A_Z = [chr(num) for num in range(65, 90)]
    # 0-9的数字
    num_0_9 = [str(num) for num in range(0, 10)]
    # 随机抽样并返回为字符串
    return ''.join(random.sample(str_a_z + str_A_Z + num_0_9, key))
```

* 在生成图片时，要将此次生成的验证码存储至redis，并设置过期时间

```python
from captcha.image import ImageCaptcha
def make_verify_image(code_str, image_uuid=None):
    # 保存验证码到redis中，并设置过期时间
    redis.set(uuid,img_code_str,60)
    # 生成图片验证码
    image = ImageCaptcha().generate_image(code_str)
    # 把Image对象写入到IO流中
    out = BytesIO()
    image.save(out, "jpeg")
    # 返回图片内容
    return out.getvalue()
```

### 接口返回图片

接口返回图片，需要使用django提供的***FileResponse***方法，进行文件对象的返回，或者使用***HttpResponse***添加mime头部***image/jpeg***使用

生成的图片验证码，不需要存储在本地，只需要以流传输方式暂存即可，需要利用**BytesIO**模块

```python
class ImageCodeCheckView(APIView):
    def get(self, request):
        code_str = random_code(4)
        image = make_verify_image(code_str)
        return HttpResponse(image, content_type="image/jpeg")
```

### 图片验证码校验

校验图片验证码，只需要通过捕获用户输入上来的结果，与对应redis中存储的是否一致即可

```python
class ImageCodeCheckView(APIView):
    def post(self, request, image_uuid)
    # 1. 获取输入的验证码
    verify_code = request.data.get('verify_code')
    # 2. 获取redis中存储的实际生成的验证码值
    image_code = redis.get(image_uuid)
    # 3. 校验检查是否与用户输入相同
    if image_code == verify_code:
        return Response(status=200)
    else:
        return Response(status=500)
```

### 三方登录需求(钉钉、QQ、gitee)

~~~
获取钉钉url跳转地址
授权-》后台配制一个回调地址
回调处理

快速登录，借助于你在其他平台注册的账号，qq,微信，支付宝。。。
~~~

表设计

~~~
用户表
id 用户  密码  手机号  邮箱   vip等级   积分

用户信息表
用户id  个性签名  。。。。

三方登录表
id  userid  类型（平台）  uid  token  retoken  
~~~

实现流程(钉钉)

~~~
1.在钉钉开放平台注册登录账号，创建一个应用，开通授权（通讯录），配制回调地址，同意url  不同意url
2.写一个登录页面，加上钉钉图标，授权地址 <a href="ddurl">钉钉</a>,点击钉钉图标，跳转到钉钉授权页面，同意和不同意配制回调,进入我们平台的vue页面
3.在vue页面中获取code,发送axios请求调用回调接口
4.写一个回调接口
      获取code
      通过code获取token,retoken,uid
      通过uid查询三方登录表，如果不存在，通过token，uid获取用户信息，手机号，用户名。。。，写入用户表，三方登录表，如果存在查询用户表,
      userid,name,mobile jwt生成token,retoken返回给vue页面，LocalStorage存储，以后每次请求Interceptors中把token放入headers，中间件中验证。
      
 5.存入跳转到首页
      
~~~

接口文档

获取授权地址接口

请求地址：http://localhost:8000/v1/dingdingurl

请求方式:GET

参数：{"types":1}

响应：{"code":200,'url':'http://dingding.com/asfd'}



回调接口

请求地址：http://localhost:8000/v1/ddcallback

请求方式:GET

参数：{"code":'asf2343243'}

响应：{"code":200,'userid':'1',"token":'',"retoken":''}



### 3.钉钉三方登录

创建钉钉应用

开放平台地址：https://open.dingtalk.com/

 [开发流程概述 - 钉钉开放平台 (dingtalk.com)](https://open.dingtalk.com/document/orgapp/overview-of-development-process)

![img](images/p725491.png)

1.创建或加入团队，进入团队开发者后台

2.获取开发者权限（创建者拥有所有权限）

![img](images/1111.png)

3.创建应用

![img](images/image-20231218163123809.png)

4.设置回调接口（地址）

进入应用-》安全设置-》重定向URL

![img](images/image-20231218163316264.png)

4.获取client id和client secret并替换

![img](images/image-20231218163450794.png)

5.启用应用通讯录权限

![img](images/image-20231218163802083.png)

6.登录

接口文档地址：https://open.dingtalk.com/document/orgapp/obtain-identity-credentials

登录钉钉应用并授权

![img](images/image-20231218165738043.png)

获取登录token

![img](images/image-20231218165542512.png)

获取用户个人信息

![img](images/image-20231218165425940.png)

### 1.接口文档

授权常用的两种方式

授权：账号登录授权

开放平台注册账号-》注册应用-》（key secret）、配制回调地址-》获取token的接口-》token下一步操作

请求主url: http://localhost:8000/

（1）授权接口

| 接口地址 | /sflogin/                                |
| -------- | ---------------------------------------- |
| 请求方式 | Get                                      |
| 参数     | {}                                       |
| 响应     | {"code":200,"url":"http://dingding.com"} |

(2)回调接口

| 接口地址 | /ddcallback/                                 |
| -------- | -------------------------------------------- |
| 请求方式 | Get                                          |
| 参数     | {"code":'11'}                                |
| 响应     | httpRedict({"code":200,"token":"","uid":""}) |

代码实现

1.在vue页面加一个图标，写一个方法调用 获取授权接口

~~~vue
<template> 
<div> 
    <a :href="ddurl">钉钉</a>

  </div>  
</template>  
  
<script lang="ts" setup>  
import { reactive, ref, onMounted } from 'vue'  
import http from "../http"; 

const ddurl = ref()
const uid = ref()

const geturl=()=>{
  http.get('').then(res=>{
    ddurl.value = res.data.url
  })
}

onMounted(() => {  
  geturl()  
})  
~~~

2.写一个回调的vue页面

~~~vue
<template> 
<div> 
   

  </div>  
</template>  
  
<script lang="ts" setup>  
import {ref, onMounted } from 'vue'
import {route } from 'router'
#导入路由

import http from "../http"; 

const code = route.query.code

const ddcallback=()=>{
  http.post('/dingdingcallback/',{"code":code}).then(res=>{
    if(res.data.code == 200){
      router.push()
    }else{
    
    }
  })
}

onMounted(() => {  
  ddcallback()  
})  
~~~

3.回调接口

```python
class DingTalkLogin(APIView):
    def get(self, request):
        from urllib.parse import quote
        params = [
            f"redirect_uri={quote('http://127.0.0.1:8080/createuser/')}",
            "response_type=code",
            "client_id=dingqxjco4n5jjtt7ctj",
            "scope=openid",
            "prompt=consent"
        ]
        url = "https://login.dingtalk.com/oauth2/auth?" + ("&".join(params))
        return Response({"url": url})

import request
class DingTalkCallback(APIView):
    def get(self, request):
        authCode = request.query_params.get('code')

        # 根据authCode获取用户accessToken
        data = {
            "clientId": "dingqxjco4n5jjtt7ctj",
            "clientSecret": "cQJnGlcoMmz6Nnv-r0aFEpQAHqiwVK0t4yf1J_9Do8jQP1AV81iVT2M3GXHWLy53",
            "code": authCode,
            "grantType": "authorization_code"
        }
        resp = requests.post('https://api.dingtalk.com/v1.0/oauth2/userAccessToken', json=data).json()
        accessToken = resp.get('accessToken')
        uid = resp.get('openId')

        # 根据accessToken获取用户信息
        headers = {"x-acs-dingtalk-access-token": accessToken}
        resp = requests.get('https://api.dingtalk.com/v1.0/contact/users/me', headers=headers).json()
        
        name = resp.get('nick')
        
        phone = resp.get('mobile')
     
       

        # 登录，写入三方登录表和用户表
        sfl = Sflogin.objects.filter(uid=uid, types=1).first()
        if not sfl:
            # 写入用户表
            # 手机号用户存在直接绑定,不存在注册新用户
            user = Susers.objects.filter(phone=phone).first()
            if not user:
                userinfo = {
                    "name": name,
                    "phone": phone,
                    "password": phone,
                    "username": phone
                }
                us = SfUserSerializer(data=userinfo)
                if us.is_valid():
                    user = us.save()
                else:
                    return Response({"code": 10001, "msg": tostr(us.errors)})
            # 写入三方登录表
            sfinfo = {
                "types": 1,
                "token": accessToken,
                "uid": uid,
                "userid": user.id
            }
            sfs = SfLoginSerializer(data=sfinfo)
            if sfs.is_valid():
                sfs.save()
            else:
                return Response({"code": 10001, "msg": tostr(sfs.errors)})
        else:
            user = sfl.userid
            sfl.token = accessToken
            sfl.save()

        # 生成jwt token并返回前端
        payload = {"userid": user.id, "username": user.username, "exp": int(time.time()) + 60 * 60 * 2}
        token = myjwt.jwt_encode(payload)
        payload["exp"] = int(time.time() + 60 * 60 * 24 * 2)
        refreshToken = myjwt.jwt_encode(payload)
        query = [f"userid={payload['userid']}", f"username={payload['username']}", f"token={token}",
                 f"refreshToken={refreshToken}"]
        return Response({"code":200,'token':token,"userid": user.id,"retoken"})

```

退出接口

~~~python
class Logout(APIView):
    def post(self,request):
        token = request.headers.get('Authorization')
        r.set_str(token,token)
        return Response({"code":200})
        
~~~

刷新token

~~~python
class Retoken(APIView):
    def post(self,request):
        token = request.data['retoken']
        data =mjwt.jwt_decode(token)

        payload = {"userid": data['userid'], "username": data['username'], "exp": int(time.time()) + 60 * 60 * 2}
        token = myjwt.jwt_encode(payload)
        payload["exp"] = int(time.time() + 60 * 60 * 24 * 2)
        refreshToken = myjwt.jwt_encode(payload)

        return Response({"code":200,'token':token,"userid": user.id,"retoken":refreshToken})
~~~

中间件代码

~~~python
from django.utils.deprecation import MiddlewareMixin
from django.http import JsonResponse
from tools.myjwt import mjwt
from tools.myredis import r
import time,json

class PermitionMiddleware(MiddlewareMixin):
    def process_request(self,request):
        #定义一个白名单
        wlist =["/mobilecode/","/register/","/login/"]
        url=request.path
       
        if url not in wlist:
            #从头部获取token，验证token是否被修改，是否过期，是否退出，是否有权限操作
            try:
                token = request.headers.get('Authorization')
                data =mjwt.jwt_decode(token)
                now = int(time.time())
                if now >data['exp']:
                    return JsonResponse({"code":401,"message":"token过期"})
                #验证用户是否已经退出
                value =r.get_str(token)
                if value:
                    return JsonResponse({"code":401,"message":"用户已经退出，非法操作"})
            except:
                return JsonResponse({"code":401,"message":"操作异常"})
            
~~~

vue axios拦截器

~~~vue
import axios from "axios"


const http = axios.create({
    // timeout: 2500,                          // 请求超时，有大文件上传需要关闭这个配置
    baseURL: "http://localhost:8000/", // 设置api服务端的默认地址[如果基于服务端实现的跨域，这里可以填写api服务端的地址，如果基于nodejs客户端测试服务器实现的跨域，则这里不能填写api服务端地址]
    withCredentials: false, // 是否允许客户端ajax请求时携带cookie
})

// 请求拦截器
http.interceptors.request.use((config) => {
    console.log("http请求之前");
    //获取token
    let token = localStorage.getItem('token')
    if (token) {
        config.headers.Authorization = token
    }

    return config;
}, (error) => {
    console.log("http请求错误");
    return Promise.reject(error);
});


// // // 响应拦截器
http.interceptors.response.use((response) => {
    console.log(response)
    if (response.data.code == 402) {
        var retoken = localStorage.getItem('retoken')
        http.post('/retotoken', { "retoken": retoken }).then(res => {
            localStorage.setItem('token', res.data.token)
            localStorage.setItem('retoken', res.data.retoken)
            localStorage.setItem('userid', res.data.userid)
        })
    }
    if (response.data.code == 401) {
        return router.push("/login");
    } else {
        return response;
    }

}, (error) => {
    if (error.code === "ERR_NETWORK") {
        ElMessage.error("网络异常，无法请求服务端信息！");
    }
    if (error.response.status === 401) {
        ElMessage.error("未登录或登录超时！限制本次请求操作！请求登录后继续！");
        return router.push("/login");
    }

    return Promise.reject(error);
});



export default http;
~~~

微博三方登录

```python
# Create your views here.
class Wb(APIView):
    def get(self,request):
        client_id="3674019597"
        redirect_uri="http://127.0.0.1:8000/user/weiboCallback/"
        url = "https://api.weibo.com/oauth2/authorize?client_id=%s&response_type=code&redirect_uri=%s"%(client_id,redirect_uri)
        return Response({"code":200,"url":url})

import json,time

class WbCallback(APIView):

    def get(self,request):
        code = request.GET.get("code")
        data = {"client_id":'3674019597',"client_secret":"7ae99bc0d54ead29fc8d1b9fabd78587",
    "grant_type":"authorization_code",
    'redirect_uri':'http://127.0.0.1:8000/user/weiboCallback/','code':code}
        url = "https://api.weibo.com/oauth2/access_token"
        res = requests.post(url,data=data)
        print(res.text)
        resdata = json.loads(res.text)
    #     1.获取code，accress_token接口发起Post请求，uid和token-》
        uid = resdata['uid']
        token = resdata['access_token']
        
    # 2.通过uid去sf_login表中查询，如果存在，联表查询用户信息，用用户信息生成token跳转到vue
        sflogin = SfLogin.objects.filter(uid=uid,token=token).first()
        if sflogin:
            user = sflogin.userid
            jwt_payload_handler = api_settings.JWT_PAYLOAD_HANDLER
            jwt_encode_handler = api_settings.JWT_ENCODE_HANDLER
            user.exptime = int(time.time())
            payload = jwt_payload_handler(user)
            token = jwt_encode_handler(payload)
            return redirect("http://localhost:8080/#/updateToken?userid="+str(user.id)+"&token="+token)
        else:
            return redirect("http://localhost:8080/#/bindMobile?uid="+str(uid)+"&token="+token)

    def post(self,request):
        #获取参数
        data = json.loads(request.body)
        mobile = data['mobile']
        uid = data['uid']
        token = data['token']
        # 5.提交，根据手机号查询用户表，如果存在写入三方登录表
        user = UserInfo.objects.filter(mobile=mobile).first()
        # 6.如果不存在，写入用户表，写入三方登录表
        if not user:
            user = UserInfo(mobile = mobile)
            user.save()
        #进行查询再写入
        sflogin =SfLogin(userid=user,uid=uid,token=token,webform='wb')
        sflogin.save()
        # 7.用用户信息生成token返回,在vue页面中存入localStorage中，跳转到首页
        jwt_payload_handler = api_settings.JWT_PAYLOAD_HANDLER
        jwt_encode_handler = api_settings.JWT_ENCODE_HANDLER
        user.username=mobile
        payload = jwt_payload_handler(user)
        token = jwt_encode_handler(payload)
        return Response({"code":200,'userid':user.id,'token':token})
获取授权的url->跳到到授权页面-》通过授权根据回调地址回调-》在回调接口中获取code->requests向access_token接口发起Post请求，获取到了uid和access_token->根据uid查询三方登录表-》如果存在获取到关联的用户信息，生成 jwt token重写向在前端-》前端存储用户信息到localStorage中-》下次请求携带token(intercepoters.request.use中统一添加token)->服务端自定义中间件-》继承middewareminxin重写process_request方法-》获取token，解析判断是否被修改，是否过期，是否退出-》如果没有继续操作
```

### qq、钉钉、微博。。。

```python
class QQ():
    def __init__(self):
        self.clientId=""
        self.clientSecret=""
        self.reurl=""
    
    def geturl(self):
        url = "https://login.dingtalk.com/oauth2/auth?redirect_uri=%s&response_type=code&client_id=%s&scope=openid corpid&state=dddd&prompt=consent"%(self.reurl,self.clientId)  
        return url
    
    def callback(self):
        pass
    
qq = QQ()

class Weixin():
    def __init__(self):
        self.clientId=""
        self.clientSecret=""
        self.reurl=""
    
    def getwxurl(self):
        url = "https://weixin.com/oauth2/auth?redirect_uri=%s&response_type=code&client_id=%s&scope=openid corpid&state=dddd&prompt=consent"%(self.reurl,self.clientId)  
        return url
    
    def callback(self):
        pass
    
weixin = Weixin()


class Dingding():
    def __init__(self):
        self.clientId=""
        self.clientSecret=""
        self.reurl=""
    
    def getddurl(self):
        url = "https://dingding.com/oauth2/auth?redirect_uri=%s&response_type=code&client_id=%s&scope=openid corpid&state=dddd&prompt=consent"%(self.reurl,self.clientId)  
        return url
    
    def callback(self):
        pass
    
dd = Dingding()
```

### 工厂模式

```
工厂模式（Factory Pattern）是一种常见的设计模式，属于创建型模式的一种。该模式主要用于创建对象，但与直接在代码中使用new关键字创建对象不同，工厂模式通过一个共同的接口来创建对象，从而将对象的创建过程与具体的使用客户端代码分离开来。

工厂模式通常涉及以下几个角色：

抽象工厂（Abstract Factory）：定义一个创建对象的接口，但不负责具体的对象创建过程。它通常是一个接口或者抽象类，其中定义了一个或多个创建对象的方法。
具体工厂（Concrete Factory）：实现抽象工厂接口，负责实际创建具体的对象。每个具体工厂都对应着一种具体的对象类型。
产品（Product）：工厂所创建的对象类型。它可以是一个接口、抽象类或者具体类。
具体产品（Concrete Product）：实现产品接口的具体对象。

工厂模式的优点包括：

降低了客户端与具体产品之间的耦合度。客户端只需要知道产品的抽象接口，而不需要知道具体实现。
提高了系统的扩展性。如果需要增加新的产品类型，只需要增加相应的具体工厂类和具体产品类，而不需要修改已有的客户端代码。
隐藏了对象的创建细节。客户端只需要调用工厂方法即可获取所需的对象，而不需要关心对象的创建过程。
然而，工厂模式也存在一些缺点：

当产品类型较多时，需要创建大量的具体工厂类和具体产品类，这可能会增加系统的复杂度。
对于简单对象来说，使用工厂模式可能会增加不必要的复杂度。
工厂模式的适用场景包括：

对象的创建逻辑复杂或多变，例如需要进行复杂的逻辑判断或处理多个步骤时。
一个对象拥有很多子类，客户端需要动态地创建这些子类的实例时。
系统需要经常扩展，并且希望将对象的创建与使用分离以提高代码的可维护性和可扩展性时。
总的来说，工厂模式是一种非常有用的设计模式，它可以帮助我们更好地组织代码、降低耦合度、提高系统的扩展性和可维护性。然而，在使用时也需要注意其适用场景和可能带来的缺点。
```

实现步骤

~~~
1.定义抽象类，继承abc模块ABC类，在抽象类中定义1个抽象方法
2.定义具体工厂，qq,weibo,weixin，继续抽象类，重写抽象类中的所有抽象方法
3.定义产品类，在产品类中定义一个方法，获取实体对象
4.调用实体类的方法操作
~~~



python代码实现

```python
from abc import ABC, abstractmethod
import sys


# 定义一个抽象类
class Factory(ABC):
    @abstractmethod
    def geturl(self):
        pass

    @abstractmethod
    def callback(self, code):
        pass


# 具体实现类 qq
class Qq(Factory):
    def geturl(self):
        return "http://qq.com/"

    def callback(self, code):
        # 通过 code 获取用户信息
        # 返回用户
        return {"mobile": 13423423, 'uid': '11'}


# 具体实现类 dingding
class Dingding(Factory):
    def geturl(self):
        return "http://dingding.com/"

    def callback(self, code):
        # 通过 code 获取用户信息
        # 返回用户
        return {"mobile": 13423423, 'uid': '11'}

 
# 具体实现类 dingding  gitee
class Gitee(Factory):
    def geturl(self):
        return "http://gitee.com/"

    def callback(self, code):
        # 通过 code 获取用户信息
        # 返回用户
        return {"mobile": 13423423, 'uid': '11'}

# 定义一个产品类
class Product:
    def get_sl_class(self, types):
        # 将小写的类型名转换为大写开头的类名
        class_name = types.capitalize()
        # 获取当前模块
        current_module = sys.modules[__name__]
        try:
            # 使用反射获取类对象
            target_class = getattr(current_module, class_name)
            if issubclass(target_class, Factory):
                return target_class()
        except AttributeError:
            print(f"未找到名为 {class_name} 的类。")
        return None


p = Product()


class Wb(APIView):
    def get(self,request):
       types = request.GET.get('types')
       class_name = p.get_sl_class(types)
       url = class_name.geturl()
       return Response(class_name.geturl())
    
   	def post(self,request):
        types = request.data['types']
        code = request.data['code']
        class_name = p.get_sl_class(types)
        userinfo = class_name.callback(code)
        #查询三方登录表。，，，
```

- **医疗设备管理系统**：在医疗平台中，不同类型的医疗设备具有各自独特的属性和功能。工厂模式可以用于创建各种医疗设备对象，根据设备的类型（如 X 光机、B 超机、CT 扫描仪等）来创建相应的设备实例，并为其配置初始参数和功能。这样可以将设备的创建过程封装在工厂类中，便于管理和维护设备对象的创建逻辑。同时，当需要添加新类型的医疗设备时，只需在工厂类中添加相应的创建逻辑，而无需在所有使用设备的地方进行修改，提高了系统的可扩展性和可维护性。

  ~~~python
  from abc import ABC, abstractmethod
  import sys
  
  
  # 定义一个抽象类
  class Factory(ABC):
      @abstractmethod
      def connection(self):
          pass
  
      @abstractmethod
      def getdata(self, code):
          pass
  
  
  # 具体实现类 qq
  class Xxx(Factory):
      def connection(self):
          ds = Dataset()
          ds.PatientID = '123456'
          ds.StudyInstanceUID = '1.2.3.4.5'
  
          responses = assoc.send_c_find(ds, ModalityWorklistInformationFind)
          return responses
  
      def getdata(self, code):
          # 通过 code 获取用户信息
          # 返回用户
          return {"mobile": 13423423, 'uid': '11'}
  
  
  # 具体实现类 dingding
  class Dingding(Factory):
      def geturl(self):
          return "http://dingding.com/"
  
      def callback(self, code):
          # 通过 code 获取用户信息
          # 返回用户
          return {"mobile": 13423423, 'uid': '11'}
  
   
  # 具体实现类 dingding  gitee
  class Gitee(Factory):
      def geturl(self):
          return "http://gitee.com/"
  
      def callback(self, code):
          # 通过 code 获取用户信息
          # 返回用户
          return {"mobile": 13423423, 'uid': '11'}
  
  # 定义一个产品类
  class Product:
      def get_sl_class(self, types):
          # 将小写的类型名转换为大写开头的类名
          class_name = types.capitalize()
          # 获取当前模块
          current_module = sys.modules[__name__]
          try:
              # 使用反射获取类对象
              target_class = getattr(current_module, class_name)
              if issubclass(target_class, Factory):
                  return target_class()
          except AttributeError:
              print(f"未找到名为 {class_name} 的类。")
          return None
  
  
  p = Product()
  class Wb(APIView):
      def get(self,request):
         types = request.GET.get('types')
         class_name = p.get_sl_class(types)
         url = class_name.geturl()
         return Response(class_name.geturl())
  ~~~

### 常用的设计模式有哪些

~~~~
工厂模块
观察者模式
策略模式
装饰器模式
建造者模式

boss平台是一个的招。。。。。基于这个的需求帮我生成观察者模式的5个应用场景

~~~~

### 2. 观察者模式（Observer Pattern）

~~~
主体
观察者
绑定
明星消息，推荐粉丝

1.粉丝登录，关注按钮
dict = {“明星id”:[{1:2},{2:1},3,4]}

def send_mobile()

2.明星发布
def publish():
    userid=1
    News.objects.create()
    userlist = dict[userid]
    for i in userlist:
        threading.thread(taget=send_mobile,args=(i,))
      
~~~

~~~~
1.讲明白观察者模式
2.讲明白协程
首页-》显示医生列表-》用户登录-》点击关注医生（写入用户医生关注表）{"医生id"：[1,2]} json.dump存入redis字符串
医生登录-》个人中心-》发布-》输入信息（写入发布信息表，读取redis中的粉丝，发邮件通知，协程）
~~~~

**核心思想**：定义对象间的一对多依赖关系，当 “被观察者” 状态变化时，自动通知所有 “观察者” 并触发更新，实现松耦合的联动响应。

**应用场景**：

- 事件通知系统，如：
  - 社交媒体动态（博主发布新内容，粉丝收到推送）。
  - 股票行情软件（股价变动时，所有订阅该股票的用户界面实时刷新）。
- 状态同步场景，如：
  - 电商订单状态变更（订单从 “待支付” 变为 “已发货” 时，同步通知库存系统、物流系统、用户 APP）。
  - 权限变更（管理员修改用户权限后，所有关联的系统模块自动刷新权限校验规则）。

~~~python
from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Query
from pydantic import BaseModel
from typing import Dict, Set, Optional
import asyncio
from datetime import datetime
from uuid import uuid4


# 1. 数据模型定义
class User(BaseModel):
    """用户模型（博主/粉丝通用）"""
    user_id: int
    username: str


class Post(BaseModel):
    """动态内容模型"""
    post_id: str = str(uuid4())  # 自动生成唯一ID
    blogger_id: int  # 博主ID
    content: str  # 动态内容
    timestamp: datetime = datetime.now()  # 发布时间


class PostRequest(BaseModel):
    """发布动态的请求参数"""
    blogger_id: int
    content: str


# 2. 主题（Subject）管理类：维护博主-粉丝订阅关系
class BloggerSubject:
    def __init__(self):
        # 存储结构：{博主ID: {粉丝ID集合}}
        self.subscriptions: Dict[int, Set[int]] = {}
        self.lock = asyncio.Lock()  # 并发安全锁

    async def subscribe(self, blogger_id: int, fan_id: int):
        """粉丝订阅博主"""
        async with self.lock:
            if blogger_id not in self.subscriptions:
                self.subscriptions[blogger_id] = set()
            self.subscriptions[blogger_id].add(fan_id)

    async def unsubscribe(self, blogger_id: int, fan_id: int):
        """粉丝取消订阅博主"""
        async with self.lock:
            if blogger_id in self.subscriptions:
                self.subscriptions[blogger_id].discard(fan_id)
                # 若博主无粉丝，清理键节省内存
                if not self.subscriptions[blogger_id]:
                    del self.subscriptions[blogger_id]

    async def get_fans(self, blogger_id: int) -> Set[int]:
        """获取博主的所有粉丝ID"""
        async with self.lock:
            return self.subscriptions.get(blogger_id, set()).copy()


# 3. 全局实例初始化
app = FastAPI(title="社交媒体动态推送系统（观察者模式）")
blogger_subject = BloggerSubject()  # 主题实例
# 存储粉丝的WebSocket连接：{粉丝ID: WebSocket对象}
fan_connections: Dict[int, WebSocket] = {}
connection_lock = asyncio.Lock()  # 保护连接的并发安全


# 4. 辅助函数：向粉丝推送动态
async def push_to_fan(fan_id: int, post: Post):
    """通过WebSocket向单个粉丝推送新动态"""
    async with connection_lock:
        ws = fan_connections.get(fan_id)  # 获取粉丝的连接
    
    if ws:
        try:
            # 构造推送消息
            push_msg = {
                "type": "new_post",
                "message": f"博主 {post.blogger_id} 发布了新动态！",
                "post": post.dict()
            }
            await ws.send_json(push_msg)  # 发送JSON消息
        except Exception as e:
            print(f"推送失败（粉丝 {fan_id}）：{str(e)}")


# 5. 核心接口实现
@app.post("/posts", response_model=Post, description="博主发布新动态")
async def create_post(req: PostRequest):
    # 1. 创建动态
    post = Post(blogger_id=req.blogger_id, content=req.content)
    
    # 2. 获取该博主的所有粉丝
    fans = await blogger_subject.get_fans(req.blogger_id)
    
    # 3. 向所有粉丝推送动态（并发执行，提升效率）
    if fans:
        await asyncio.gather(*[push_to_fan(fan_id, post) for fan_id in fans])
    
    return post


@app.post("/subscribe", description="粉丝订阅博主")
async def subscribe(blogger_id: int = Query(...), fan_id: int = Query(...)):
    await blogger_subject.subscribe(blogger_id, fan_id)
    return {"code": 200, "msg": f"粉丝 {fan_id} 已订阅博主 {blogger_id}"}


@app.post("/unsubscribe", description="粉丝取消订阅博主")
async def unsubscribe(blogger_id: int = Query(...), fan_id: int = Query(...)):
    await blogger_subject.unsubscribe(blogger_id, fan_id)
    return {"code": 200, "msg": f"粉丝 {fan_id} 已取消订阅博主 {blogger_id}"}


@app.websocket("/ws/fan/{fan_id}")
async def fan_websocket(websocket: WebSocket, fan_id: int):
    """粉丝建立WebSocket连接，用于接收推送"""
    # 1. 建立连接
    await websocket.accept()
    async with connection_lock:
        fan_connections[fan_id] = websocket  # 保存连接
    print(f"粉丝 {fan_id} 已连接")

    try:
        # 2. 保持连接（可接收客户端心跳等消息）
        while True:
            await websocket.receive_text()  # 阻塞等待，维持连接
    except WebSocketDisconnect:
        # 3. 断开连接时清理
        async with connection_lock:
            if fan_id in fan_connections:
                del fan_connections[fan_id]
        print(f"粉丝 {fan_id} 断开连接")
    except Exception as e:
        print(f"连接异常（粉丝 {fan_id}）：{str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
~~~

### 3. 策略模式（Strategy Pattern）

**核心思想**：定义一系列算法（策略），将每个算法封装成独立类，使它们可互相替换，调用方根据场景动态选择算法，避免大量 if-else 判断。

**应用场景**：

- 存在多种同类业务规则，如：
  - 支付系统（支付宝、微信、银联等不同支付策略，根据用户选择切换）。
  - 排序算法（根据数据规模选择快速排序、归并排序或冒泡排序）。
- 业务规则频繁变化，如：
  - 电商折扣策略（节日折扣、会员折扣、满减折扣等，可动态组合或替换）。
  - 物流计价方式（重量计价、体积计价、距离计价等，根据商品类型切换）。

~~~python
from abc import ABC, abstractmethod
from pydantic import BaseModel
from typing import List, Dict, Optional, Union
from fastapi import FastAPI, HTTPException


# 1. 抽象策略定义
class DiscountStrategy(ABC):
    @abstractmethod
    async def calculate(
        self, current_amount: float, order_info: "OrderInfo"
    ) -> Dict[str, Union[float, str]]:
        """计算折扣金额并返回明细"""
        pass


# 2. 具体折扣策略实现
class FestivalDiscount(DiscountStrategy):
    def __init__(self, festival_config: Dict[str, float]):
        self.festival_config = festival_config

    async def calculate(self, current_amount: float, order_info: "OrderInfo"):
        if not order_info.festival or order_info.festival not in self.festival_config:
            return {"discount": 0.0, "detail": "不适用节日折扣"}
        
        discount_rate = self.festival_config[order_info.festival]
        discount = current_amount * (1 - discount_rate)
        return {
            "discount": round(discount, 2),
            "detail": f"节日[{order_info.festival}]折扣：{discount_rate*10}折，优惠{discount:.2f}元"
        }


class MemberDiscount(DiscountStrategy):
    def __init__(self, member_config: Dict[str, float]):
        self.member_config = member_config

    async def calculate(self, current_amount: float, order_info: "OrderInfo"):
        if not order_info.member_level or order_info.member_level not in self.member_config:
            return {"discount": 0.0, "detail": "不适用会员折扣"}
        
        discount_rate = self.member_config[order_info.member_level]
        discount = current_amount * (1 - discount_rate)
        return {
            "discount": round(discount, 2),
            "detail": f"会员[{order_info.member_level}]折扣：{discount_rate*10}折，优惠{discount:.2f}元"
        }


class FullReductionDiscount(DiscountStrategy):
    def __init__(self, full_reduction_config: List[tuple]):
        self.full_reduction_config = sorted(full_reduction_config, key=lambda x: x[0], reverse=True)

    async def calculate(self, current_amount: float, order_info: "OrderInfo"):
        for full_amount, reduce_amount in self.full_reduction_config:
            if current_amount >= full_amount:
                return {
                    "discount": round(reduce_amount, 2),
                    "detail": f"满{full_amount}减{reduce_amount}，优惠{reduce_amount:.2f}元"
                }
        return {"discount": 0.0, "detail": "不满足满减条件"}


# 3. 策略上下文管理
class DiscountContext:
    def __init__(self):
        self.strategies: List[DiscountStrategy] = []

    def add_strategy(self, strategy: DiscountStrategy):
        self.strategies.append(strategy)

    def clear_strategies(self):
        self.strategies = []

    async def execute(self, order_info: "OrderInfo") -> Dict[str, Union[float, List[str]]]:
        current_amount = order_info.original_amount
        total_discount = 0.0
        details = []

        for strategy in self.strategies:
            result = await strategy.calculate(current_amount, order_info)
            discount = result["discount"]
            if discount > 0:
                total_discount += discount
                current_amount -= discount
            details.append(result["detail"])

        return {
            "original_amount": order_info.original_amount,
            "total_discount": round(total_discount, 2),
            "final_amount": round(current_amount, 2),
            "details": details
        }


# 4. 数据模型定义
class OrderInfo(BaseModel):
    original_amount: float  # 订单原始金额
    member_level: Optional[str] = None  # 会员等级（如"黄金"）
    festival: Optional[str] = None  # 节日（如"双十一"）


class DiscountRequest(BaseModel):
    order_info: OrderInfo
    strategy_types: List[str]  # 策略类型列表（如["full_reduction", "member"]）


class DiscountResponse(BaseModel):
    original_amount: float
    total_discount: float
    final_amount: float
    details: List[str]


# 5. FastAPI应用初始化
app = FastAPI(title="电商折扣策略系统（策略模式）")

# 策略配置（实际可从数据库/配置中心加载）
STRATEGY_CONFIG = {
    "festival": FestivalDiscount({
        "春节": 0.9,    # 9折
        "双十一": 0.8,  # 8折
        "国庆": 0.95    # 9.5折
    }),
    "member": MemberDiscount({
        "普通": 0.95,   # 9.5折
        "黄金": 0.9,    # 9折
        "钻石": 0.85    # 8.5折
    }),
    "full_reduction": FullReductionDiscount([
        (100, 10),     # 满100减10
        (200, 30),     # 满200减30
        (500, 80),     # 满500减80
        (1000, 200)    # 满1000减200
    ])
}


# 6. 折扣计算接口
@app.post("/calculate_discount", response_model=DiscountResponse)
async def calculate_discount(request: DiscountRequest):
    context = DiscountContext()

    # 验证并添加策略
    for strategy_type in request.strategy_types:
        if strategy_type not in STRATEGY_CONFIG:
            raise HTTPException(status_code=400, detail=f"未知策略类型：{strategy_type}")
        context.add_strategy(STRATEGY_CONFIG[strategy_type])

    # 执行折扣计算
    result = await context.execute(request.order_info)
    return result


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
~~~



### 4. 装饰器模式（Decorator Pattern）

**核心思想**：动态地给对象添加额外功能，不改变原类结构，通过 “包装” 方式扩展功能，比继承更灵活。

**应用场景**：

- 功能需要灵活组合，如：
  - 咖啡店订单系统（基础咖啡 + 牛奶 + 糖 + 奶油，每种配料都是一个装饰器，可任意组合）。
  - IO 流处理（Java 中的 BufferedInputStream 装饰 FileInputStream，增加缓冲功能；DataInputStream 装饰它，增加数据类型处理功能）。
- 避免多层继承导致的类爆炸，如：
  - 图形界面组件（给按钮添加边框、阴影、点击音效等功能，每个功能通过装饰器实现，而非创建 ButtonWithBorder、ButtonWithShadow 等子类）。

### 5. 建造者模式（Builder Pattern）

**核心思想**：将复杂对象的构建过程与表示分离，通过 “建造者” 逐步构建对象，最终由 “指挥者” 组装，支持创建不同配置的对象。

**应用场景**：

- 对象属性多且可选，构造复杂，如：
  - 电商订单（包含商品列表、收货地址、支付方式、优惠券、发票等，用户可灵活选择配置）。
  - 文档生成器（Word 文档可包含标题、正文、图片、表格等，建造者按步骤组装）。
- 需要统一构建流程但结果多样化，如：
  - 汽车制造（相同的组装流程，但可建造 SUV、轿车、卡车等不同车型）。
  - 配置文件生成（JSON、XML、YAML 的构建流程相似，但格式不同，由不同建造者实现）。

工厂模式对三方登录的封装

```
我之前做的是一个医疗平台，我们的平台是03年上线的，我是21年加入公司的，之前支持手机号用户名以及三方登录多种登录方式，我去之前已经有QQ,微信，。。。有四五种已经写好了，让我加钉钉登录，加的时候我看了以前的代码，每一种都一个单独的类，方法也不统一，导致调用的时候得去看不同的类。基于当前的问题我做工厂模式对他进行了重构。工厂模式是一种大型的设计模式，主要以工厂批量生产的方式实现，优点生产者和消费者解偶，符合高内聚低偶合的设计理念，一般用于比较复杂的系统。具体的实现流程是先定义一个抽象类，定义抽象方法主要是建立规范。在python中可以通过继承abc类来实现，抽象的特点是只能被继承不能被实例化，抽象类中定义两个抽象方法，用absctractmethod装饰器的方法实现，抽象方法的特性是只有方法名没有方法体。第二步定义具体的实现类，比如QQ，微博类等。第三步定义一个工厂类，工厂类中定义一个方法，主要用于实例化操作类。通过实例化工厂类达到方法的统一调用。以钉钉为例，所有的三方登录流程都一样，都是获取授权地址，跳转授权通过回调地址进行回调，在回调接口中获取到code进行uid的获取，通过uid查询三方登录表，判断是否存在，如果存在用用户信息调用jwt生成token返回。客户端存储在localStorage中,在vue的Interceptors.request.use中统一添加token，服务端用中间件进行验证判断是否有权限操作。
```

### 单例模式

```
引用计数
标记清除
分代回收

单例模式（Singleton Pattern）是一种创建型设计模式，它确保一个类只有一个实例，并提供一个全局访问点来访问这个唯一实例。在Python中，可以通过多种方式实现单例模式。
```

### 1. 使用模块导入

~~~
from   import 缓存
~~~



在Python中，模块天然就是单例的。当你导入一个模块时，Python只会执行该模块一次，因此模块中定义的所有变量和函数都会作为模块的属性被缓存起来。

```
# singleton_module.py  
class Singleton:  
    def __init__(self):  
        pass  
  
    # 其他方法...  
  
# 访问单例  
singleton_instance = Singleton_module.Singleton()

   
```

### 2. 使用装饰器

可以通过装饰器来简化单例模式的实现。

```
def singleton(cls):  
    instances = {} 
  
    def get_instance(*args, **kwargs):  
        if cls not in instances:
               with threading.lock():
                   instances[cls] = cls(*args, **kwargs)
                time.sleep()
        return instances[cls]  
    return get_instance  
  
@singleton  
class MyClass:  
    pass  
  
# 访问单例  
instance1 = MyClass()  
instance2 = MyClass()  
assert instance1 is instance2  # 两者是同一个实例
```



```
装饰器在原有功能不变的基础上加上新的功能。底层采用闭包理念实现。内外函数嵌套，外层函数返回内层函数，内层函数引用外部函数的变量。装饰器分为有参装饰器和无参装饰器。当func有多个装饰器时，装饰器会按照从下到上的顺序对func进行装饰，也就是最靠近函数的装饰器最先应用装饰，执行的时候从上往下执行。两个以上func被两个及以上装饰器装饰的时候会报错。导入functools包用wraps方法装饰一下。应用场景权限验证，接口执行时间统计，接口过滤.
基于项目写一个有参一个无参的写一个多个装饰器装饰的案例

@promition
@app.router(methods=["POST","GET"],"/login")
def login():

@promition
@app.router(methods=["POST","GET"],"/reg")
def reg():



```

有参装饰器

~~~python
def repeat(num_times):
    @functools.wraps(*args, **kwargs)
    def decorator(func):
        def wrapper(*args, **kwargs):
            print(num_times)
            result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator


@repeat(3)
def greet(name):
    print(f"Hello, {name}!")
    
@repeat(2)
def greet1(name):
    print(f"Hello1, {name}!")
    
greet('aa')
print("######")
greet1('bb')
~~~

同一个函数使用多个装饰器

~~~python
def repeat(num_times):
    def decorator(func):
        def wrapper(*args, **kwargs):
            print("repeat start")
            result = func(*args, **kwargs)
            print("repeat end")
            return result
        return wrapper
    return decorator


def repeat1(num_times):
    def decorator(func):
        def wrapper(*args, **kwargs):
            print("repeat1 start")
            result = func(*args, **kwargs)
            print("repeat1 end")
            return result
        return wrapper
    return decorator


@repeat(3)
@repeat1(3)
def greet(name):
    print(f"Hello, {name}!")
    
    
greet('aa')
#结果
# repeat start
# repeat1 start
# Hello, aa!
# repeat1 end
# repeat end

@func1()
@app.route()
def reg():
  
  
@func1()
@app.route()
def login():


~~~

线程安全的单例模式

```python
import threading

def singleton(cls):  
    instances = {} 
    def get_instance(*args, **kwargs): 
        if cls not in instances:
        	  with threading.lock():
        			instances[cls] = cls(*args, **kwargs)  
        return instances[cls]  
    return get_instance  
  
@singleton  
class MyClass:  
    pass  
  
# 访问单例  
instance1 = MyClass()  
instance2 = MyClass()  
# assert instance1 is instance2  # 两者是同一个实例
print(id(instance1))
print(id(instance2))
```



### 3. 使用`__new__`方法

重写类的`__new__`方法，该方法负责创建实例。

```
class Singleton:  
    _instance = None  
    def __new__(cls, *args, **kwargs):  
        if cls._instance is None: 
            with threading.lock():
            	cls._instance = super().__new__(cls)  
        return cls._instance  
  
    # 如果需要初始化方法，可以单独定义__init__  
    def __init__(self):  
        if hasattr(self, '_initialized'):  
            return  
        self._initialized = True  
        # 初始化代码...  
  
# 访问单例  
instance1 = Singleton()  
instance2 = Singleton()  
assert instance1 is instance2  # 两者是同一个实例
```

### 4. 使用元类（Metaclass）

元类是用于创建类的类。通过元类，我们可以在类被创建时控制其行为，从而确保单例。

```
class SingletonType(type):  
    _instances = {}  
    def __call__(cls, *args, **kwargs):  
        if cls not in cls._instances:  
            cls._instances[cls] = super(SingletonType, cls).__call__(*args, **kwargs)  
        return cls._instances[cls]  
  
class MyClass(metaclass=SingletonType):  
    pass  
  
# 访问单例  
instance1 = MyClass()  
instance2 = MyClass()  
assert instance1 is instance2  # 两者是同一个实例
1.实现工厂模式，集成在项目中
2.写一个两个函数被两个装饰器装饰的案例，functools解决
3.用装饰器实现单例模式
4.用_new__实现单例模式
5.总结类中的常用的魔法方法及作用
```

~~~
1.三方登录调通
2.选择2个设计模式两个场景在项目中调通
3.写2段话术
~~~





