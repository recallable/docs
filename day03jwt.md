1.后台管理系统-》权限管理（rbac）

~~~python
资源表、角色表、角色资源表、用户表

class Resource(models.Model):
    name = models.CharField(max_length=30,unique=True)
    pid = models.ForeignKey('self',on_delete=models.SET_NULL,null=True)
    url = models.CharField(max_length=100)
    
    class Meta:  
        verbose_name = '资源表'  
        verbose_name_plural = '资源表'  
        db_table = "resource"
        
class Roles(models.Model):
    name = models.CharField(max_length=30,unique=True)
    pid = models.ForeignKey('self',on_delete=models.SET_NULL,null=True)
    resource = models.ManyToManyField(Resource)
    
    class Meta:  
        verbose_name = '角色表'  
        verbose_name_plural = '角色表'  
        db_table = "roles"
        
        
class AdminUser(models.Model):
    name = models.CharField(max_length=30,unique=True)
    role = models.ForeignKey(Roles,on_delete=models.CASCADE)
    class Meta:  
        verbose_name = '用户表'  
        verbose_name_plural = '用户表'  
        db_table = "admin_user"  
        
        
class ResourceInterface(models.Model):
    resid = models.ForeignKey(Resource,on_delete=models.SET_NULL,null=True,related_name='interface')
    url = models.CharField(max_length=100)
    
    class Meta:  
        verbose_name = '接口权限表'  
        verbose_name_plural = '接口权限表'  
        db_table = "resource_interface"  
        
~~~

2.资源管理添加展示、角色管理添加展示、角色配制资源、用户

~~~python
class ResourseView(APIView):
    def post(self,request):
        data = request.data
        ser = ResourceSer(data=data)
        if ser.is_valid():
            ser.save()
            return Response({"code":200,'mes':''})
        else:
            return Response({"code":10010,'mes':ser.errors})
    def get(self,request):
        pass
        
from django.core.paginator import Paginator   
        
class RolesView(APIView):
    def post(self,request):
        data = request.data
        ser = ResourceSer(data=data)
        if ser.is_valid():
            ser.save()
            return Response({"code":200,'mes':''})
        else:
            return Response({"code":10010,'mes':ser.errors})
    def get(self,request):
        #获取角色列表、搜索、分页
        sname = request.GET.get('sname')
        page_size = int(request.GET.get('page_size',1))
        page = int(request.GET.get('page',1))
        #查询
        if sname:
            roles = Roles.objects.filter(name=sname).all()
        else:
            roles = Roles.objects.all()
           
        pag = Paginator(roles,page_size)
        #获取当前页的数据
        rdata = pag.page(page)
        ser = RolesSer(rdata,many=True)
        #引入分页类处理
        #返回数据
        return Response({"code":200,'rlist':ser.data,'total':pag.count})
        
#获取资源列表及此角色对应的所有资源
class RolesResourseView(APIView):
    def get(self,request):
        #获取roleid
        roleid = request.GET.get('roleid')
        #获取所有资源pid_id >0
        res = Resource.objects.filter(pid_id__gt=0).all()
        #数组重组  key label
        reslist = [{"key":i.id,'label':i.name} for i in res]
        #获取角色
        role = Roles.objects.filter(id=roleid).first()
        #获取角色对应的资源
        values1 = list(role.resource.values('id'))
        print(values1)
        resource = role.resource.all()
        values = [i.id for i in resource]
        #返回资源id列表
        return Response({"code":200,'reslist':reslist,'values':values})
    
    def post(self,request):
        #获取到角色id,选中的资源列表
        roleid = request.data['roleid']
        checklist = request.data['checklist']
        #删除此角色之前的资源列表
        roles = Roles.objects.filter(id=roleid).first()
        roles.resource.clear()
        roles.resource.add(*checklist)
       
        return Response({"code":200,'mes':'添加成功'})
~~~

3.使用

（1）在系统中初始化一个超级管理  admin  182..... 

​        在资源表中添加   权限管理  

​                                         资源管理

​                                         角色管理   

​                                          用户管理

~~~
project.sql
insert into resource values(0,'权限管理',0,''),(0,'角色管理',1,'/roles'),(0,'权限管理',0,'');
insert into roles values(0,'超级管理员');
insert into admin_user values(0,'1234235245');
insert into resource_interface values(0,1,'roles'),(0,1,'rolesresourse');
~~~

(2)admin登录

获取手机号验证码，查询adminuser表，如果存在，根据角色获取资源（vue展示）、资源url(vue 白名单过滤)、token、userid。接口资源列表（redis）

myjwt封装

~~~python
from medical.settings import SECRET_KEY
import jwt

class MJwt():
    def __init__(self):
        self.secret = SECRET_KEY

    #加密
    def jwt_encode(self,data):
        return jwt.encode(data,self.secret,algorithm="HS256")

    #解密
    def jwt_decode(self,token):
        return jwt.decode(token,self.secret,algorithms="HS256")

mjwt = MJwt()
~~~

myredis封装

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
    def list_push(self,key,value):
        return self.r.lpush(key,value)

    def list_pop(self,key):
        return self.r.rpop(key)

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

登录接口代码

~~~python
from tools.myjwt import mjwt
from tools.myredis import r
import time,json

def xtree(reslist):
   if len(reslist)<=0:
      return reslist
    
   returnlist=[]
   ids=[]
   #取出所有父类
  for i in reslist:
    dict = {"id":i['pid'],'name':i['pname'],'son':[]}
    if i['pid'] not in ids:
      returnlist.append(dict)
      ids.append(i['pid'])
   #把子类加到父类中
  for j in reslist:
      for index,m in enumerate(returnlist):
        if j['pid'] == m['id']:
            returnlist[index]['son'].append({"id":j['id'],'name':j['name'],'url':j['url']})
        
    
#登录接口
class Login(APIView):
    def get(self,request):
        mobile = request.data['mobile']
        code = request.data['code']
        ausers = AdminUser.objects.filter(mobile=mobile).first()
        #是否存在
        if ausers:
          #如果存在，根据角色获取资源（vue展示）、资源url(vue 白名单过滤)、token、userid。接口资源列表（redis）
          resource = ausers.roles.resource.all()
          #menulist菜单
          menulist=[]
          #资源urllist
          urllist=[]
          #接口资源列表
          interfacelist=[]
          #资源idlist
          #遍历
          for i in resource:
              dict ={"id":i.id,"name":i.name,'url':i.url,'pid':i.pid.id,'pname':i.pid.name}
              menulist.append(dict)
              urllist.append(i.url)
              idlist.append(i.id)
          #获取接口资源列表
           resinter =ResourceInterface.objects.filter(resid__in=idlist).values('interface_url')
           interfacelist = [i.interface_url for i in resinter]
          #存入redis
          r.set_str("res"+str(ausers.roles.id),json.dumps(interfacelist))
          #数据结构的重组
          mlist = xtree(menulist)
          token = mjwt.jwt_encode({"userid":ausers.id,'exp':int(time.time())})
          return Response({"code":200,'mlist':mlist,'urllist':urllist,'token':token,'userid':ausers.id})
          
        else:
          return Response({"code":10010,'mes':"登录失败，用户不存在"})
        	 
~~~

vue处理

~~~vue
登录接口中获取到信息，存入localStrorage
<template>
<div>
  
</div>
</template>

<script lang="ts" setup>
import {ref,onMounted}  from 'vue'
import http from '../../http'

const login=()=>{
    http.post('admin/login/').then(res=>{
        let data = res.data.mlist
        let urldata = res.data.urllist
        localStorage.setItem('menulist',JSON.stringify(data))
        localStorage.setItem('urldata',JSON.stringify(urldata))
        localStorage.setItem('token',res.data.token)
    })
}
onMounted(()=>{
    login()
})
</script>
~~~

每个axios请求都携带token,在axios封装代码

~~~js
import axios from "axios"

import router from "../router"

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


// // 响应拦截器
http.interceptors.response.use((response) => {
    console.log(response)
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

vue白名单过滤，在路由的页面中加以下代码

~~~js
router.beforeEach((to, from, next) => {
    var reslist = ['/login']
    if (reslist.indexOf(to.path) == -1) {
        var token = localStorage.getItem('token')
        if (token) {
            //验证是否在权限列表中
            var menulist = localStorage.getItem('urldata')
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
~~~

后台进行验证

装饰器

~~~python
def has_permission(role):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            user_id = request.user.get('id')
            user_role = get_user_role_from_db(user_id)  # 自定义函数从数据库查询用户角色
            if user_role == role:
                return func(*args, **kwargs)
            else:
                abort(403)
        return wrapper
    return decorator
~~~

自定义中间件，在settings的同级下新一个文件promition.py

~~~python
from django.utils.deprecation import MiddlewareMixin
from django.http import JsonResponse
from tools.myjwt import mjwt
from tools.myredis import r
import time,json

class PermitionMiddleware(MiddlewareMixin):
    def process_request(self,request):
        #定义白名单
        wlist = ['admin/login/','admin/sendsms/']
        #获取token，url指的是接口地址
        url = request.path
        if url not in wlist:
            #解析验证
            try:
                token = request.headers.get('Authorization')
                data = mjwt.jwt_decode(token)
                #是否过期
                if int(time.time())> int(data['data']['exp']):
                    return JsonResponse({"code":401})
                #是否过期
                #是否有权限操作
                userid = data['data']['userid']
                #查询用户表，获取roleid
                #查询redis根据roleid
                #如果存在判断url是否在权限列表中 json.loads() 
                #如果不存在，根据角色获取资源列表，存入redis 
                
                #从redis中获取token,如果存在，说明已经退出，返回401没有权限操作
                plist = r.get_str('user1promition')
                if plist:
                   plist = json.loads(plist)
                   if url not in plist:
                         return JsonResponse({"code":402})
                 else:
              			#没有权限，用roleid获取存入redis
            except:
                return JsonResponse({"code":401})
         
~~~

无线级分类读取

~~~python
[{"id":2,"name":'用户管理',"pid":1,"pname":"权限管理"},{"id":3,"name":'资源管理',"pid":1,"pname":"权限管理"}]

[{"id":1,"name":'权限管理',"pid":0},{"id":2,"name":'用户管理',"pid":1},{"id":3,"name":'资源管理',"pid":1},{"id":4,"name":'角色管理',"pid":1}]

[{"id":1,"name":'权限管理',"son":[{},{}]}]

def xtree(data):
    if len(data)<=0:
        return data 
    #先把列表解析成字典
    dict = {}
    for i in data:
        id = i['id']
        dict[id] = i
   #{"1":{"id":1,"name":'权限管理',"pid":0,'son':[{}]},"2":{"id":2,"name":'用户管理',"pid":1}}
    rlist=[]
    #遍历，判断如果是类父类加入列表，如果不是放到父类下
    #rlist=[{"id":1,"name":'权限管理',"pid":0,'son':[{}]},{"id":3,"name":'审核管理',"pid":0}]
    for j in data:
        pid = j['pid']
        if pid == 0:
            rlist.append(j)
        else:
            if 'son' not in dict[pid]:
                dict[pid]['son']=[]
            dict[pid]['son'].append(j)
    return rlist
~~~

rbac1角色的继承

基础只能被继承，不能做为单独的角色使用

1.在角色表中添加一个字段pid

~~~
角色表
id  name   pid
1   基础角色  0
2   讲师      1
2   班主任    1
~~~

2.用户选择权限，有下拉列表

~~~
Roles.objects.filter(pid__gt=0).all()
~~~

3.添加角色修改

![image-20241218140703643](/Users/hanxiaobai/Library/Application Support/typora-user-images/image-20241218140703643.png)

角色配制资源

~~~python
获取所有资源
获取此角色已经选中资源，自己和父类的对应的资源

class RolesResourseView(APIView):
    def get(self,request):
        #获取roleid
        roleid = request.GET.get('roleid')
        #获取所有资源pid_id >0
        res = Resource.objects.filter(pid_id__gt=0).all()
        #数组重组  key label
        reslist = [{"key":i.id,'label':i.name} for i in res]
        #获取角色
        role = Roles.objects.filter(id=roleid).first()
        #获取角色对应的资源
        values1 = list(role.resource.values('id'))
        #获取角色继承的父类对应的资源
        values2 = list(role.pid.resource.values('id'))
        values = values1+values2
        values = [i.id for i in values]
        #返回资源id列表
        return Response({"code":200,'reslist':reslist,'values':values})
      
    def post(self,request):
        #获取到角色id,选中的资源列表
        roleid = request.data['roleid']
        #所有的
        checklist = request.data['checklist']
        #删除此角色之前的资源列表
        roles = Roles.objects.filter(id=roleid).first()
        roles.resource.clear()
        #查询父类，
        parent = roles.pid.resource.all()
        ids = [i.id for i in parent]
        reslist = set(checklist).difference(set(ids))
        roles.resource.add(*reslist)
        
~~~

4.登录接口中获取资源修改

rbac2资源的互斥

1.增加一张互斥表

~~~
res1  res2
1       2
3       4

~~~

2.给角色配制资源的时候修改

~~~python
def post(self,request):
        #获取到角色id,选中的资源列表
        roleid = request.data['roleid']
        #所有的
        checklist = request.data['checklist']
        #删除此角色之前的资源列表
        roles = Roles.objects.filter(id=roleid).first()
        roles.resource.clear()
        #查询父类，
        parent = roles.pid.resource.all()
        ids = [i.id for i in parent]
        #配制的资源
        reslist = set(checklist).difference(set(ids))
        #获取配制的所有资源
        allres = reslist + ids
        #查询互斥表
        res = 互斥表.objects.filter(res1__in=allres).all()
        #互斥资源
        res2 = [i.res2 for i in res]
        #取allres和res2的交集
        intersection = set(allres).intersection(set(res2))  
        if len(intersection)>0:
          return Response({"code":10020,"mes":""})
        roles.resource.add(*reslist)
        
~~~



