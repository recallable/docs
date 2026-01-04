1.文件上传

~~~
1.大文件上传网络慢，分片异步上传
2.传输的过程中失败了，重新上传，断点续传
3.文件安全的问题 ，防盗链


设置域名：
http://www.jy.com
http://www.mibaidu.com,公司内部处理上传的图只能在允许域名下访问
<img src="http://asfsf.com/1.jpg">
Referer:找到来源，判断来源是否在允许的域名中

4.大文件加载慢缓存，cdn加速
~~~

### 1.CDN加速

~~~
CDN是构建在现有网络基础之上的智能虚拟网络，依靠部署在各地的边缘服务器，通过中心平台的负载均衡、内容分发、调度等功能模块，使用户就近获取所需内容，降低网络拥塞，提高用户访问响应速度和命中率。

CDN加速是指通过将资源缓存在网络边缘节点，减少传输时延、减轻源站压力，从而提高网站访问速度和用户体验的技术手段。相应的，CDN加速的应用场景主要有以下几个方面：

1、静态资源加速：如图片、视频、音频等静态资源，这些资源不随着用户请求发生变化且占据大量的带宽资源，放置在CDN节点上可以使得用户可以直接从最近的节点获取静态资源，加速用户访问。

2、动态内容加速：如动态页面中的HTML、CSS等内容，虽然每次请求内容都可能不同，但CDN节点可以缓存一些常用内容，降低源站压力以及加速用户访问。

3、文件下载加速：如客户端更新、软件包、文档等可以通过CDN进行加速，避免因为带宽限制或者访问量过大导致下载速度过慢问题。

4、视频直播加速：因为直播需要实时转发视频流，而一般源站带宽资源承载能力较差，所以可以将视频内容分发到CDN节点，提高转发效率和稳定性，保证用户观看体验。

CDN加速的应用场景非常广泛，可以为静态资源、动态内容、文件下载以及视频直播等多方面提供帮助。同时，CDN节点的位置、数量和稳定性等方面，都是决定CDN加速效果的关键因素，需要根据业务需求和用户群体特点进行选择和配置。

~~~

### 七牛云cdn配制

https://developer.qiniu.com/fusion/1228/fusion-quick-start

### 2.防盗链

<img src="http://www.jy.com/static/1.jpg" />

~~~
1.七牛云平台上添加公司所有的域名
2.打开视频地址判断，获取到视频对应referer，通过referer查找允许的列表，如果存在才会播放，如果不存在，无权查看

http标准协议中有专门的字段记录referer

1、他可以追溯到请求时从哪个网站链接过来的。

2、来对于资源文件，可以跟踪到包含显示他的网页地址是什么。因此所有防盗链方法都是基于这个Referer字段
~~~

https://developer.qiniu.com/fusion/3839/domain-name-hotlinking-prevention

### 3.大文件上传

10G文件网慢、断点续传

~~~
文件大的情况下上传慢，上传失败，需要重新上传

~~~

分治算法

~~~
分：将一个大的单元分隔成无数个相同的子单元，分别对子单元进行操作
治：子单元都处理完合并成一个总的
~~~

实现步骤

~~~
1.vue uploader文件上传
<el-uploader  before-read='beforeup'  after-read="upload">文件上传</el-uploader>

upload(file):
  var fdata = new  FarmData()
  fdata.append('name',file.name)
  fdata.append('file',file.file.slice(start,end))
  fdata.append('size',tsize)
  fdata.append('current_page',1)
  
  
 beforeup():
    tsize = file.size
    size = 10*1024*1024
    tcount = tsize/size
    async  upload()
    
2.接口接收文件
  以文件名创建文件夹，1.jpg  1
  把每一片放到1文件夹下    1 2 3 4
  判断文件夹的总大小和文件实际大小是否相同，如果相同全部上传完成，合并操作，删除文件夹
~~~

文件上传失败，服务器上有大量无效的文件占用硬盘，celery定时清除

~~~
1.第一个片上传的时候，把文件总大小和文件名放入缓存中
2.当文件合并成功后从redis中清除
3.celery起一个定时任务，每天晚上12点查询redis中的文件名和文件大小，查询服务器文件夹大小和文件大小一样合并，删除redis缓存，文件大小不一样，删除文件夹
延时队列
sortedset
key            score              value
imageslist   int(time.time())   1.jpg:100
zrangebyscore(0,int(time.time())-3600)
~~~

vue代码

~~~vue
<template>
  <div>
  <van-form @submit="onSubmit">
  <van-field
    v-model="form.title"
    name="标题"
    label="标题"
    placeholder="标题"
    :rules="[{ required: true, message: '标题' }]"
  />
  <van-field
    v-model="form.content"
    name="内容"
    label="内容"
    placeholder="内容"
    :rules="[{ required: true, message: '内容' }]"
  />

  文件上传<van-uploader :after-read="afterRead" :before-read='beforeRead'/>
  <div>


  </div>

  <div style="margin: 16px;">
    <van-button round block type="info" native-type="submit">提交</van-button>
  </div>
</van-form>
  </div>
</template>

<script>
export default {
  data() {
    return {
      count:0,
      tcount:0,
      filename:'',
      file:'',
     form:{'cateid':1,'imgurl':'1.jpg','title':'','content':'','userid':1},
     lang: 'zh',
      searchword: '',
      errlist:[],
    };
  },
  methods: {
    onSubmit(values) {
      this.axios.post("adminuser/publishVedio",this.form).then(res=>{

      })
    },
    beforeRead(file){
      this.file = file
      this.filename = file.name
      //计算文件总片数
      this.tcount = Math.ceil(file.size/(1024*1024))
      return true
    },
    async uploadf(data){
       await this.axios.post('fileupload/',data).then(res=>{
          if(res.data.code ==20010){
            errlist.push(res.data.count)
          }
        })
    },
    afterRead(file){
        var data = new FormData()
        var start = this.count *(1024*1024)
        var end= (this.count+1)*(1024*1024)
        // 0  1024*1024
        // 1024*1024  2*1024*1024
        //当前上传的文件流
        data.append("file",this.file.slice(start,end))
        //文件名
        data.append("filename",this.filename)
        //一共有多大
        data.append("filesize",file.size)
        //当前上传的索引
        data.append("count",this.count)
       
        this.uploadf(data)
       
        if(this.count == this.tcount-1){
            alert('传输中')
            if(errlist.length>0){
               errlist.forEach((i)=>{
                 
               })
            }
        }else{
            this.count++
            this.afterRead(file)
        }
    },
    
  },
};
</script>

<style>

</style>
~~~

vue代码

~~~vue
<template>
  <div>
    <el-form @submit.prevent="onSubmit">
      <el-form-item label="标题" :rules="[{ required: true, message: '请输入标题' }]">
        <el-input v-model="form.title" placeholder="标题"></el-input>
      </el-form-item>
      <el-form-item label="内容" :rules="[{ required: true, message: '请输入内容' }]">
        <el-input type="textarea" v-model="form.content" placeholder="内容"></el-input>
      </el-form-item>
      <el-form-item label="文件上传">
        <el-upload
          class="upload-demo"
          ref="upload"
          :before-upload="beforeRead"
          :file-list="fileList"
          :auto-upload="false"
        >
          <el-button size="small" type="primary">选择文件</el-button>
          <template #tip>
            <div class="el-upload__tip">可以上传视频和普通文件</div>
          </template>
        </el-upload>
      </el-form-item>
      <el-form-item>
        <el-button type="primary" @click="onSubmit">提交</el-button>
      </el-form-item>
    </el-form>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import axios from 'axios';

const form = ref({
  title: '',
  content: ''
});

const chunkSize = 1024 * 1024; // 每片大小 1MB
const count = ref(0);          // 当前分片索引
const tcount = ref(0);          // 总分片数
const filename = ref('');       // 文件名
const file = ref(null);         // 文件对象
const fileList = ref([]);       // 文件列表，用于显示文件上传状态
const uploadAction = 'http://127.0.0.1:8000/file/fileupload/'; // 替换为你的上传接口
const errlist=ref([])
// 提交表单
const onSubmit = async () => {
  await uploadAllChunks(); // 上传所有分片
  axios.post('http://127.0.0.1:8000/file/fileupload/', form.value).then((res) => {
    // 处理提交结果
    alert('表单提交成功');
    //判断结果，如果失败，加入失败队列
    errlist.push(count)
  });
};

// 处理文件读取
const beforeRead = (fileObj) => {
  file.value = fileObj.raw;
  filename.value = fileObj.name;
  tcount.value = Math.ceil(file.value.size / chunkSize); // 计算总片数
  count.value = 0; // 初始化当前片数
  fileList.value.push(fileObj); // 添加到文件列表
  return false; // 阻止默认上传
};

// 上传单个分片
const uploadChunk = async (chunk, chunkIndex) => {
  const formData = new FormData();
  formData.append('file', chunk);
  formData.append('filename', filename.value);
  formData.append('tcount', tcount.value);
  formData.append('count', chunkIndex);
  formData.append('size', file.value.size); // 传入总文件大小

  const response = await axios.post(uploadAction, formData);
  return response.data;
};

// 上传所有分片
const uploadAllChunks = async () => {
  for (let i = 0; i < tcount.value; i++) {
    const start = i * chunkSize;
    const end = Math.min(start + chunkSize, file.value.size);
    const chunk = file.value.slice(start, end);

    const uploadResult = await uploadChunk(chunk, i);
    if (uploadResult.code === 200) {
      console.log(`分片 ${i + 1}/${tcount.value} 上传成功`);
    } else if (uploadResult.code === 10011) {
      console.log(`分片 ${i + 1}/${tcount.value} 上传完成，继续上传`);
    } else {
      
      alert('上传失败');
      return;
    }
  }
  alert('所有分片上传成功');
};
</script>

<style scoped>
.upload-demo {
  margin-bottom: 20px;
}
</style>

~~~



django代码

配制

~~~python
STATIC_URL = '/static/'
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATICFILES_DIRS = [
    os.path.join(BASE_DIR, 'static'),
]
#定义上传文件夹的路径
UPLOAD_ROOT = os.path.join(BASE_DIR,'static/upload')
~~~



~~~python
from .views import *
from django.urls import path,re_path
from videoadmin.settings import UPLOAD_ROOT
#导入文件路由库
from django.views.static import serve


urlpatterns = [
    path('geturl', Wb.as_view()),
    path('user/weiboCallback/',WbCallback.as_view()),
    re_path('^upload/(?P<path>.*)$',serve,{'document_root':UPLOAD_ROOT}), 
    path('fileupload',fileupload),
    # path('wsconn/<int:id>',websocketLink),
    # path('sendsms',websocketSendsms),
    path('recommend_movies',recommend_movies)
]
~~~



~~~python
import os   
from videoadmin import settings  

import os   
import shutil
 
def get_folder_size(folder_path):
    total_size = 0
    for dirpath, dirnames, filenames in os.walk(folder_path):
        for f in filenames:
            fp = os.path.join(dirpath, f)
            try:
                size = os.path.getsize(fp)
                total_size += size
            except OSError:
                pass  # Ignore files that can't be accessed
    return total_size
import uuid
#文件上传
def fileupload(request):
    #获取参数
    data = request.POST
    img = request.FILES.get('file')
    filename = data['filename']
    tcount = int(data['tcount'])
    count = int(data['count'])
    size = int(data['size'])
    fname = uuid.uuid1().hex
    #上传代码 os.rename() uuid.uuid().hex
    arr = filename.split('.')
    filepath = f'./static/upload/{filename}'
    if not os.path.exists(filepath):
        os.mkdir(f'./static/upload/{filename}')
    
    with open(f'./static/upload/{filename}/{count}', 'wb') as f:
        for chunk in img.chunks():
            f.write(chunk)
            # f.close()
            
    try:
      fsize = get_folder_size(filepath)
      if size == fsize:
          #合并
          with open(f'./static/upload/{fname}.{arr[1]}', 'wb') as f:
              for i in range(tcount):
                  with open(f'./static/upload/{filename}/{i}', 'rb') as chunk:
                      f.write(chunk.read())
          #删除文件夹
          # if os.path.exists(filepath):
          #     shutil.rmtree(filepath)
           #os.remove(f'./static/upload/{filename}/{i}')
          return JsonResponse({"code":200})
      else:
           return JsonResponse({"code":10010})
   except:
       return return JsonResponse({"code":20010,'count':count})
~~~

Celery清除没上传成功的文件

Myredis.py封装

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
        return self.r.keys(key+"*")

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
# userid =1
# goodsid = 2
# count =1
# ischecked=1
# key = "us"+str(userid)+"goodsid"+str(goodsid)
# r.hash_add(key,'id',goodsid)
# r.hash_add(key,'count',count)
# r.hash_add(key,'is_checked',1)
# userid =1
# goodsid = 3
# count =2
# ischecked=1
# key = "us"+str(userid)+"goodsid"+str(goodsid)
# r.hash_add(key,'id',goodsid)
# r.hash_add(key,'count',count)
# r.hash_add(key,'is_checked',1)
# keys = r.get_key("us1") #user1goods1  user1goods2  
# #hash_getall
# for i in keys:
#     key = i.decode()
#     obj = r.hash_getall(key)
#     print(obj)
# #     {b'id': b'3', b'count': b'2', b'is_checked': b'1'}
# # {b'id': b'2', b'count': b'1', b'is_checked': b'1'}
#     for k,v in obj.items():
#         kk = k.decode()
#         vv = v.decode()
#         r.hash_add(key,'is_checked',0)



# r.hash_add('doctor1user1','name','zs')
# r.hash_add('doctor1user1','id','1')
# r.hash_add('doctor1user2','name','lishi')
# r.hash_add('doctor1user2','id','2')
# list = r.get_key('doctor1*')
# reslist = []
# for i in list:
#     key = i.decode()
#     values = r.hash_getall(key)
#     # print(values)
#     # {b'name': b'lishi', b'id': b'2'}
#     dict ={}
#     for k,v in values.items():
#         sk = k.decode()
#         sv = v.decode()
#         dict[sk] = sv
#     reslist.append(dict)
# print(reslist)       
# r.zset_zadd('cancleorder',int(time.time()),'1001')
# r.zset_zadd('cancleorder',int(time.time()),'1002')
# r.zset_zadd('cancleorder',int(time.time()),'1003')
# r.zset_zrem('cancleorder','1001')
# time.sleep(1)
# print(r.zset_zrangebyscore('cancleorder',0,int(time.time())))


# r.setnx_str('storecount',20)
# r.str_incr('storecount',-1)
# r.decr_str('storecount',20)
# print(r.get_str('storecount'))

# r.set_str('a','b')
# print(r.get_str('a'))
# times = int(time.time())
# r.zset_zadd('orderscancel1',times,'1001')
# r.zset_zadd('orderscancel1',times,'1002')
# r.zset_zadd('orderscancel1',times,'1003')
# r.zset_zrem('orderscancel1',1003)
# print(r.zset_zrangebyscore('orderscancel1',0,int(time.time())))

# r.list_push('setdockertest',1001)
# r.list_push('setdockertest',1002)
# print(r.list_lrange('setdockertest',0,-1))

# r.list_lpushrpop('setdockertest','setdockertest1')
# print(r.list_lrange('setdockertest',0,-1))
# print(r.list_lrange('setdockertest1',0,-1))

# print(r.list_pop('setdockertest'))
# print(r.list_lrange('setdockertest',0,-1))
#分配业务处理

# r.hash_add('user1course1','name','java课程')
# r.hash_add('user1course1','is_check','true')
# r.hash_add('user1course1','price','10')

# r.hash_add('user1course2','name','python课程')
# r.hash_add('user1course2','is_check','false')
# r.hash_add('user1course2','price','100')

# r.hash_hdel('user1course1','name')
# print(r.hash_getall('user1course1'))

# print(r.get_key('user1*'))
# r.set_str('name','xiaom')
# r.set_str('age',10)
# r.incr_str('age',2)
# print(r.get_str('age'))
~~~



~~~
1.在上传的中加入到队列中
  r.zset_add('uploadfile','asfasdf.jpg',int(time.time()))
2.合并成功后从队列中删除
r.zrem('uploadfile','asfasdf.jpg')
3.celery写一个定时任务
  list = r.zrangebyscore('uploadfile',0,int(time.time())-24*60*60)
  #删除文件夹
 
  for i in list:
       filename = i.decode()
       filepath = f'./static/upload/{filename}'
   # if os.path.exists(filepath):
        #     shutil.rmtree(filepath)
        

       #根据文件名查询文件大小
       score =  (filename)
       filepath = ""+filename
       if  os.path.exists(filepath):
           fsize = get_folder_size(filepath)
       if size == fsize:
          #合并
          with open(f'./static/upload/{fname}.{arr[1]}', 'wb') as f:
              for i in range(tcount):
                  with open(f'./static/upload/{filename}/{i}', 'rb') as chunk:
                      f.write(chunk.read())
                   
                   
          #删除文件夹
        #if os.path.exists(filepath):
        	#shutil.rmtree(filepath)
       #删除列队中的文件
      
         
           
       
~~~

### 实现流程

~~~
1.Vue页面入口，定义初始化操作，定义一个errorlist
2. before-read中计算文件总大小、总片数、文件名（return true）
3.after-read中构造 data上传数据，splice切割当前文件流，判断是否最后一次，如果是判断errorlist，如果不是递归调用自己
4.上一个async异步上传方法,如果失败发生异常写入errorlist
5.django文件配制
6.写一个上传的接口，接收请求处理
7.celery拖底机制，处理已经上传完一半有问题的文件的清除，上传的时候加入到zset中，全并后在zset中删除。celery定时任务，从队列中取出前一天的数据，从服务器上删除文件夹
~~~



