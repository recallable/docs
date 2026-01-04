聊天系统

用户界面

首页加一个按钮，在线咨询，用户点击在线咨询（登录成功后操作，uuid生成一个唯一的值，存在cookie中）-》弹出一个页面，历史聊天消息，输入框点击 发送

客服登录-》咨询列表-》点击咨询列表-》已连接并且分配给这个客服人员名字-》点击用户名-》建立websocket

![image-20241107140003833](images/image-20241107140003833.png)

![image-20241107140908310](images/image-20241107140908310.png)

实现步骤

~~~
1.客服登录，点击回复消息，建立websocket，参数是'kefu3'，加入客服房间号
2.在首页加一个在线咨询，点击跳转到新页面，建立websocket，参数是'user3',分配客服加入房间号，向客服的房间号推送消息
3.客服点击用户列表，建立websocket，房间号和用户房间号一致，互相发送消息，发到房间号中。vue onmessage到消息显示
4.历史消息存储redis
5.ai医生，人工医生，把聊天记录存入mysql.读取mysql中数据放入向量数据库，rag
~~~

客服：

1.在资源表中添加资源，添加客服角色，角色配制资源，添加用户配制角色

2.客服登录-》用户列表

用户vue页面

~~~python
<template>
<div>
<div id="maincharts" style="width:200px;height:300px;">333</div>

 <el-row>
    <el-col :span="10"><div class="grid-content ep-bg-purple-dark" />
    <ul>
   
   <li v-for="i in meslist">{{i}}</li>
    </ul>
    </el-col>
  
 </el-row>
<input v-model='mes'/>
<button @click="send">提交</button>
  
  
</div>
</template>

<script lang="ts" setup>
import {ref,onMounted}  from 'vue'
import { useRoute } from 'vue-router'
import * as echarts from 'echarts';



//搜索用的
const socket = ref(null)
const mlist=ref([{"id":1,"name":"张三"},{"id":2,"name":"李四"}])
const errormes = ref()
const namelist=ref([])
const valuelist = ref([])
const meslist = ref([])
const mes=ref()
const route = useRoute()
const userid = route.query.id


const send=()=>{
   
    socket.value.send(JSON.stringify({"userid":userid,'mes':mes.value}))
}


const initwesockt=()=>{
    socket.value = new WebSocket("ws://localhost:8000/room/"+userid+"/");

    // 当客户端和服务端刚创建好连接(self.accept)之后，自动触发.
    socket.value.onopen =  (event)=>{
        console.log("连接成功")
    }

    // 回调函数，客户端接收服务端消息
    socket.value.onmessage =  (event)=>{
    
        var data  = JSON.parse(event.data)
        console.log(data)
        meslist.value.push(data['message'])
        //data {"name":'zs',"id":1}
        // errormes.value = data['errormes']
        // namelist.value = data['namelist']
        // valuelist.value = data['valuelist']
        // initecharts()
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

客服vue页面

~~~vue
<template>
<div>


 <el-row>
    <el-col :span="10"><div class="grid-content ep-bg-purple-dark" />
    <ul>
   <li v-for="i in userlist">
   <el-button @click="userconn(i.id)">{{i.name}}</el-button>
   </li>
   
    </ul>

    消息列表
    <ul>
    <li v-for="m in usermes">{{m}}</li>
    </ul>
    </el-col>
    <input v-model="sendmes" />

   <button @click="send()">发送消息</button>
 </el-row>

  
  
</div>
</template>

<script lang="ts" setup>
import {ref,onMounted}  from 'vue'
import { useRoute } from 'vue-router'
import * as echarts from 'echarts';



//搜索用的
const socket = ref(null)
const usersocket = ref(null)
const route = useRoute()
const userid = route.query.id
const userlist = ref([])
const usermes = ref([])
const userconnid= ref()
const sendmes = ref()
const usermeslist=ref([])



const userconn=(uid)=>{
    usermeslist.value.push({"id":userconnid,"mes":usermes.value})
    userconnid.value = uid
    //遍历消息列表
    usermes.value = []
    usermeslist.value.forEach((i)=>{
        if(i['id'] == uid){
            usermes.value=i['mes']
        }
    })

    const uid_ = "user"+uid
    usersocket.value = new WebSocket("ws://localhost:8000/room/"+uid_+"/");

    // 当客户端和服务端刚创建好连接(self.accept)之后，自动触发.
    usersocket.value.onopen =  (event)=>{
        console.log("连接成功")
    }

    // 回调函数，客户端接收服务端消息
    usersocket.value.onmessage =  (event)=>{
        var data  = JSON.parse(event.data)
        console.log(data)
        usermes.value.push(data['message'])
    }
}

const send = ()=>{
     usersocket.value.send(JSON.stringify({"userid":"user"+userconnid.value,'mes':sendmes.value}))
}
const initwesockt=()=>{
    socket.value = new WebSocket("ws://localhost:8000/room/"+userid+"/");

    // 当客户端和服务端刚创建好连接(self.accept)之后，自动触发.
    socket.value.onopen =  (event)=>{
        console.log("连接成功")
    }

    // 回调函数，客户端接收服务端消息
    socket.value.onmessage =  (event)=>{
    
        var data  = JSON.parse(event.data)
        console.log(data)
        var flag = true
        userlist.value.forEach((i)=>{
            if(i['id'] == data['id']){
                flag =false
            }
        })
        if(flag){
            userlist.value.push(data)
        }
    }
}

onMounted(()=>{
    initwesockt()
})
</script>



~~~

Django websocket代码

~~~python
from channels.generic.websocket import WebsocketConsumer
from channels.exceptions import StopConsumer

from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer


import json

def process_string(input_string,userstr):
    index = input_string.find(userstr)
    if index!= -1:
        return input_string[index + len(userstr):]
    else:
        return None


class ChatConsumer(WebsocketConsumer):  # 继承WebsocketConsumer
#    room_name = 'chat_all_data'
   def websocket_connect(self, message):
        kefuid=1001
        print("有人进行连接了。。。。")
        #获取用户id   user1   kefu1
        self.group_name = self.scope['url_route']['kwargs']['group']
        print(self.group_name)
        #参数处理
        userid = process_string(self.group_name,'user')
        if userid:
            #判断,如果是用户，分配客服，userid+kefuid做为房间号（11）
            room = str(userid)+str(kefuid)
            #如果是客服，用客户编号做为房间号
            async_to_sync(self.channel_layer.group_add)(str(room), self.channel_name)
            #把用户名推送给客服{"id"=1,"name":324245}
            channel_layer = get_channel_layer()
            mesdata = {"id":userid,"name":"用户"+str(userid)}
            #定义一个用户列表，存入redis，新用户加入列表中，key:客服id  value：用户列表
            async_to_sync(channel_layer.group_send)(
                str(kefuid),#房间组名
                {
                    'type':'send_to_chrome', #消费者中处理的函数
                    'data':mesdata
                }
            )
        else:
            async_to_sync(self.channel_layer.group_add)(str(kefuid), self.channel_name)
            #从redis中获取用户列表，发送给客服
            
       # 有客户端向后端发送 WebSocket 连接的请求时，自动触发(握手)
        self.accept()
       

   def websocket_receive(self, message):
        kefuid=1001
       # 浏览器基于 WebSocket 向后端发送数据，自动触发接收消息
       #消息持久化 mysql  redis
        
        print(message['text'])
        data = json.loads(message['text'])
    #    {"userid":userid,'mes':mes.value}
        userid = process_string(data['userid'],'user')
        room = str(userid)+str(kefuid)
        channel_layer = get_channel_layer()
        #redis中消息  key：房间号  value:['','']
        async_to_sync(channel_layer.group_send)(
            str(room),#房间组名
            {
                'type':'send_to_chrome', #消费者中处理的函数
                'data':{"message":data['mes']}
            }
        )


       
    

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



动态分配客服

~~~
kflist = ['1001','1002','1003']
number = hash(userid)%len(kflist)
kfid = kflist[number]

~~~

视频流传输

~~~vue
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

### ai智能客服替换一部分客服人员

~~~
点击我要咨询-》建立websocket连接-》输入问题-》在服务端获取到问题查询向量数据库，查询的时候指定k=3召回3条，prompt对问题和答案优化-》调用发送的方法向房间号中发送信息-》多轮对话memory实现-》假如现在已经进行10轮对话-》memory保存的是10轮问答数据
1.答案分散和混乱-》从memory中获取所有数据，只拿最后三轮，把memory清空，把三轮写入memory
2.答案搜索不到或者不精准的问题，如何优化
   1.获取数据，数据进行处理，向量化存储到向量数据库，调用faissdb.add，索引为doctor_acticel。调用大模型用处理后的数据生成100个问题，把问题以另外一个question_doctor存储
   2.当用户提问的时候，先根据问题去question_doctor这个索引中查询相似的问题，再根据相似的问题去索引为doctor_acticel查询答案
   
   
本地化部署和微调
~~~

历史消息存储

用户刚上线看留言

~~~
redis字符串，key:房间号，value:消息列表
客服或者用户调用send的时候
room = str(data['room'])+'1001'
#获取历史消息
messvalue = r.str_get(room)
mess =json.loads(messvalue)
message = data['mes']
mess.append({"message":message,'from':str(userid)})
r.str_set(room,json.dumps(mess))
~~~



客服刚上线，看用户列表，点击用户查询用户历史消息

Kf.vue

~~~
<template>
<div>
用户列表 
<ul>
<li v-for="i in userlist" :key="i.id">
<el-button @click="changeuser(i.id)">{{i.name}}</el-button>
</li>
</ul>

<ul>
<li v-for="i in meslist">{{i.mes}}</li>

</ul>

 <el-row>
    <el-col :span="10"><div class="grid-content ep-bg-purple-dark" />
   <el-input v-model="mes"></el-input>
   <el-button @click="send">提交</el-button>
    </el-col>
  
 </el-row>

  
  
</div>
</template>

<script lang="ts" setup>
import {ref,onMounted}  from 'vue'

//搜索用的
const socket = ref(null)
const usersocket = ref(null)
const data = ref()
const userlist=ref([])
const mes=ref()
const meslist=ref([])
const uid = ref('')


const send=()=>{
    usersocket.value.send(JSON.stringify({"mes":mes.value,"userid":"user"+uid.value,"kefuid":"1001"}))
}

const changeuser=(id)=>{
    uid.value = id
    //建立用户的websocket
    var userid = 'user'+uid.value
    usersocket.value = new WebSocket("ws://localhost:8000/room/"+userid+"/");

    // 当客户端和服务端刚创建好连接(self.accept)之后，自动触发.
    usersocket.value.onopen =  (event)=>{
        console.log("连接成功")
    }

    // 回调函数，客户端接收服务端消息
    usersocket.value.onmessage =  (event)=>{
    
        // data.value=event.data用户列表
        console.log(event.data)
        meslist.value.push(JSON.parse(event.data))
        //data {"name":'zs',"id":1}
       
        //mlist.value.push(data)
    }


}
const initwesockt=()=>{
    socket.value = new WebSocket("ws://localhost:8000/room/kefu1001/");

    // 当客户端和服务端刚创建好连接(self.accept)之后，自动触发.
    socket.value.onopen =  (event)=>{
        console.log("连接成功")
    }

    // 回调函数，客户端接收服务端消息
    socket.value.onmessage =  (event)=>{
    
        // data.value=event.data用户列表
        console.log(event.data)
        var udict =JSON.parse(event.data)
        userlist.value.push(udict)
        // var flag = true
        // //data {"name":'zs',"id":1}
        // userlist.value.forEach((ele)=>{
        //     if(ele['id'] == udict.id){
        //         flag = false
        //     }
        // })

        // if(flag){
        //     userlist.value.push(udict)
        // }
       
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

User.vue

~~~
<template>
<div>

<ul>
<li v-for="i in meslist">{{i.mes}}</li>

</ul>

 <el-row>
    <el-col :span="10"><div class="grid-content ep-bg-purple-dark" />
   <el-input v-model="mes"></el-input>
   <el-button @click="send">提交</el-button>
    </el-col>
  
 </el-row>

  

  
  
</div>
</template>

<script lang="ts" setup>
import {ref,onMounted}  from 'vue'
import {useRoute}  from 'vue-router'

const route = useRoute()
const userid=route.query.id

//搜索用的
const socket = ref(null)
const data = ref()

const mes=ref()
const meslist=ref([])

const send=()=>{

}

const initwesockt=()=>{
    var uid = 'user'+userid
    socket.value = new WebSocket("ws://localhost:8000/room/"+uid+"/");

    // 当客户端和服务端刚创建好连接(self.accept)之后，自动触发.
    socket.value.onopen =  (event)=>{
        console.log("连接成功")
    }

    // 回调函数，客户端接收服务端消息
    socket.value.onmessage =  (event)=>{
    
        // data.value=event.data
        console.log(event.data)
        //data {"name":'zs',"id":1}
       
        meslist.value.push(JSON.parse(event.data))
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

接口代码consumers.py

~~~
from channels.generic.websocket import WebsocketConsumer
from channels.exceptions import StopConsumer

from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer


import json
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
import random
from tools.myredis import r
# userlist =[]

# def process_string(input_string,userstr):
#     index = input_string.find(userstr)
#     if index!= -1:
#         return input_string[index + len(userstr):]
#     else:
#         return None
    
# userlist=[]

# from ollama import Client
# def sendmes(ask):
#     client = Client(
#     host='http://localhost:11434'  #大模型所在服务器的地址  
#     )
    

#     response = client.chat(model='nezahatkorkmaz/deepseek-v3', messages=[
#     {
#         'role': 'system',
#         'content': '你是一个乐于助人的助手'
#     },
#     {
#         'role': 'user',
#         'content': ask,
#     },
#     ])
#     print("@@@@")
#     print(response['message']['content'])
#     return response['message']['content']

# #初始化三个客服
kelist=[1001,1001,1001]
roomlist=[]
class ChatConsumer(WebsocketConsumer):  # 继承WebsocketConsumer
#    room_name = 'chat_all_data'
   def websocket_connect(self, message):
        print("有人进行连接了。。。。")
        self.group_name = self.scope['url_route']['kwargs']['group']
        # async_to_sync(self.channel_layer.group_add)(str(self.group_name), self.channel_name)
        
        #判断是用户还是客服  user1
        #如果是用户，分配客服，加入房间号，并且推荐消息到客服房间号
        if self.group_name.find('user')>=0:
            #获取用户id
            arr =self.group_name.split("user")
            #分配客服
            number = int(hash(arr[1])%len(kelist))
            print(number)
            kefuid=kelist[number]
            #user11001
            room = str(self.group_name) +str(kefuid)
            async_to_sync(self.channel_layer.group_add)(room, self.channel_name)
            #给客服发送推送消息
            if room not in roomlist:
            
                channel_layer = get_channel_layer()
                kroom = 'kefu'+str(kefuid)
                print("发慈禧太后客服：：："+str(kroom))
                async_to_sync(channel_layer.group_send)(
                    str(kroom),#房间组名
                    {
                        'type':'send_to_chrome', #消费者中处理的函数
                        'data':{"id":arr[1],"name":str(arr[1])+'号用户'}
                    } 
                )
                roomlist.append(room)
            #用户和客服的绑定r.set(self.group_name,room)
            
        else:
            print("客服：：："+self.group_name)
            async_to_sync(self.channel_layer.group_add)(str(self.group_name), self.channel_name)
        #如果是客服加入客服房间号
       
        
        # aicode = '1001'
        # cls = ChatConsumer
        # self.room_group_name = cls.room_name
        # print(self.scope['url_route']['kwargs'])
        # self.group_name = self.scope['url_route']['kwargs']['group']
        #user1
        # if self.group_name.find('user')>=0:
        #     #用户 user11001
        #     room = self.group_name + aicode
        #     async_to_sync(self.channel_layer.group_add)('user11001', self.channel_name)
        #     #当前的用户信息发送给客服{"userid":1,'name':'zs'}
           
        #     userid = process_string(self.group_name,'user')
          
        #     name ='zs'+str(userid)
        #     if name not in userlist:
        #         print("*****"+name)
        #         channel_layer = get_channel_layer()
        #         async_to_sync(channel_layer.group_send)(
        #             str(aicode),#房间组名
        #             {
        #                 'type':'send_to_chrome', #消费者中处理的函数
        #                 'data':{"id":userid,"name":name}
        #             } 
        #         )
        #         userlist.append(name)
                
            #用户链接，给用户发历史消息
            # message =r.get_str(room)
            # if message:
            #     message=json.loads(message)
            #     for i in message:
            #         channel_layer = get_channel_layer()
            #         async_to_sync(channel_layer.group_send)(
            #             room,#房间组名
            #             {
            #                 'type':'send_to_chrome', #消费者中处理的函数
            #                 'data':i
            #             } 
            #         )
            
            #将用户加入用户列表
            # user ={"id":userid,"name":name}
            # ulist =r.get_str('userlist')
            # flag = True
            # if ulist:
            #     ulist = json.loads(ulist)
            #     for i in ulist:
            #         if userid == i['id']:
            #             flag = False
            # else:
            #     ulist=[]
            # if flag:
            #     ulist.append(user)
            #     r.set_str('userlist',json.dumps(ulist))
                        
                
            
        # else:
            #客服
        # async_to_sync(self.channel_layer.group_add)(str("1"), self.channel_name)
        # self.group_name = "2"
        # async_to_sync(self.channel_layer.group_add)(str(self.group_name), self.channel_name)
            # channel_layer = get_channel_layer()
            # ulist =r.get_str('userlist')
            # if ulist:
            #     ulist =json.loads(ulist)
            #     for i in ulist:
            #         async_to_sync(channel_layer.group_send)(
            #             str(aicode),#房间组名
            #             {
            #                 'type':'send_to_chrome', #消费者中处理的函数
            #                 'data':{"id":i.id,"name":i.name}
            #             } 
            #         )
            
      
       # 有客户端向后端发送 WebSocket 连接的请求时，自动触发(握手)
        self.accept()
       

   def websocket_receive(self, message):
       #{"mes":mes.value,"userid":uid.value}
       # 浏览器基于 WebSocket 向后端发送数据，自动触发接收消息
       #消息持久化 mysql  redis
       #---ai start
        mes = message['text']
        # {"mes":smes.value,"userid":'user'+userid}
        mes =json.loads(mes)
        userid = mes['userid']
        #从redis中获取房间号
        # room =r.get(userid)
        room = str(userid) +str("1001")
        channel_layer = get_channel_layer()
        async_to_sync(channel_layer.group_send)(
            str(room),#房间组名
            {
                'type':'send_to_chrome', #消费者中处理的函数
                'data':mes
            }
        )
        #存入mysql,问答 问答
        
        # print(mes)
        # answer =sendmes(mes)
        # channel_layer = get_channel_layer()
      
        # async_to_sync(channel_layer.group_send)(
        #     'user11001',#房间组名
        #     {
        #         'type':'send_to_chrome', #消费者中处理的函数
        #         'data':{"message":answer,'from':'user11001'}
        #     }
        # )
       #---ai end
    #     print(message['text'])
    #     data = json.loads(message['text'])
    #     message = data['mes']
    #     room = str(data['room'])+'1001'
        
    #     userid = process_string(str(data['room']),'user')
    # # #    self.send(message)
    #     channel_layer = get_channel_layer()
      
    #     async_to_sync(channel_layer.group_send)(
    #         room,#房间组名
    #         {
    #             'type':'send_to_chrome', #消费者中处理的函数
    #             'data':{"message":message,'from':str(userid)}
    #         }
    #     )
        
        # redis字符串，key:房间号，value:消息列表
        # 客服或者用户调用send的时候
       
        #获取历史消息
        # messvalue = r.str_get(room)
        # if messvalue:
        #     mess =json.loads(messvalue)
        # else:
        #     mess=[]
        # mess.append({"message":message,'from':str(userid)})
        # r.str_set(room,json.dumps(mess))


       
    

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

ai客服重构

需求分析

~~~
智能导诊与预问诊：患者在医疗平台输入症状，如 “最近一周头痛，伴有恶心”，AI 利用自然语言处理技术理解患者描述，结合医学知识库，快速给出可能的疾病方向，如偏头痛、颅内压增高等，并推荐合适的科室，同时进行预问诊，询问头痛频率、疼痛程度、是否有诱因等细节信息，形成初步病历，方便医生快速了解病情，提高就诊效率 。例如北京安贞医院的 AI “导诊助手”，患者使用其微信小程序，从预约挂号到候诊、检查等环节都有 AI 引导，实测就诊时间至少节省 15 分钟 。
~~~

实现流程

~~~
1.vue 页面，输入症状
2.写一个接口获取输入
3.查询向量库，返回用户得了什么病，“心脏病”，查询向量库另外一个索引，查询科室{“id”:1001,'name':"内科"}
4.解析科室信息，查询医生表，返回医生列表（有号）
5.解析医生列表在vue页面显示
6.用户点击在线问诊，跳转到订单支付页面，支付完成。点击聊天和医生聊天 websocket
~~~

rag重点

~~~
1.收集数据，数据处理，存储
2.如何评估rag
3.评估出问题如果优化
~~~

1.收集数据，数据处理，存储

~~~
爬虫：网站（requests+bs4）
业务收集：mysql记录表  问题-》科室
模型蒸馏：提示词（要素构建），让模型生成100对

向量化入库
{"心脏病":"......"}
{"心脏病":"......"}
{"感冒":"......"}
{"感冒":"......"}

心脏病
向量化入库2
{"id":1,"name":"内科","desc":"心脏病\"}与mysql科室表匹配

doctors=Doctor.objecst.filter(dept_id=1,status=2).all()

~~~

1.法律平台，帮我写一份律师函

数据收集

~~~
pdf
word
~~~

项目中应用

~~~
faiss向量存储构建知识库
  知识库来源、大小、节构的处理
  
memory：多轮对话记性功能
usermessage:用户的问题
aimessage:ai回答

用户说：我要报险
ai说：请提供身份证号
用户说：我23424234234234234234
ai说：你名下有份保险   车险   人    养老，请问你要处理的是哪个保险
车险  ：
用户说：我要报车险

memeory所有信息记录：回答当前的时候借助以前的对话，对话太多会产生幻觉会导致回答不精准。只留最近的3轮或者5轮对话。
~~~



业务需求

~~~
辅助医学影像诊断：医生上传患者的 X 光、CT、MRI 等影像数据至医疗平台，AI 快速分析影像，识别出细微病变特征。在肺癌早期筛查中，AI 能够检测出难以被人眼察觉的微小肺部结节，标注出可能病变位置，为医生提供诊断参考，提升诊断效率与准确性，降低漏诊、误诊概率 。
~~~

~~~
1.用户上传x光片
2.连接x光机器，输入用户的唯一编号查询
3.DICOM 处理库：pydicom（解析 DICOM 文件）、pynetdicom（实现 DICOM 网络通信）。
4.dcm格式文件
5.ocr图片识别唐雨柔dcm信息，获取参数
6.根据参数查询  [{"id":1,"name":"肺炎",'':[-122345,234242]}]
7.根据“肺炎”名字查询faiss微量数据库，解决方案。建议：，注意事项，
~~~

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
    
db = DB()
~~~

聊天系统

~~~
用户问题？
预处理：1.分词
       2.提示词 ,我们系统目前支持三种类型的问题，分别为，用户的问题
       3.es
       
向量数据库查询，prompt模型处理，返回
分配医生（人工客服）
~~~

实现流程

~~~
1.在首页，在线资讯按钮，点击个按钮判断是否登录，如果登录跳转到，如果没登录，用uuid生成一个用户，进入写一个Vue页面，onMouted建立websocket,携带userid  问题页面,分配客服，推送用户信息到'service'+userid

2.写一个客服页面，左侧显示用户列表，右侧显示内容和回答页面，onMouted建立websocket,携带'service'+userid

3.客服点击用户，建立websocket，携带参数userid
~~~

