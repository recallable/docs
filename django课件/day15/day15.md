### 1.vue创建项目

~~~

npm install -g cnpm --registry=https://registry.npm.taobao.org

cnpm install  -g  @vue-cli@2.96

vue -V

vue init webpack 项目名

cd mypro

cnpm install 

cnpm run dev

~~~



### 2.vue配制

cnpm install axios@1.3.4 --save

~~~


import axios from 'axios'
Vue.prototype.axios = axios;
axios.defaults.baseURL = "http://127.0.0.1:8000/"


import ElementUI from 'element-ui';
import 'element-ui/lib/theme-chalk/index.css';
~~~



### 3.跨域配制

pip install django-cors-headers

~~~python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',
    'corsheaders',
    'users',
    'vadmin',
]

CORS_ALLOW_CREDENTIALS = True #允许携带cookies
#允许所有域名跨域,[有这个，就无需配置白名单] 【优先选择】
CORS_ORIGIN_ALLOW_ALL = True 

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    # 'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    # 'users.middleware.PomitionWare'
]




~~~

### 4.v-model数据又向绑定

~~~vue
<template>

  <div>
  用户名<input v-model="uname">
  密码<input v-model="passwd">
  <button @click="login">提交</button>
  <div>
  </div>
    <div>
  </div>
    <div>
  </div>
  </div>

</template>

<script>
export default {
    data(){
        return{
            uname:'',
            passwd:'',
          stulist:[],
          stu:{}
        }
    },

    methods: {
        login(){
            //弹框
            alert(this.uname)
            alert(this.passwd)
            //在控制台中打印
            // console.log("34234234")
            // console.log(this.passwd)
        },
      reg(){
        
        
      }
    },

}
</script>

<style>

</style>
~~~

### 5.v-for

~~~vue
<template>
  <div>
 <ul>
 <li v-for="s in stulist" :key="s.id">{{s.name}}</li>
 {{student.id}}-- {{student.name}}

 {{page}}
 </ul>
  
  </div>
</template>

<script>
export default {
    data(){
        return{
            stulist:[{"id":1,'name':'zs'},{"id":1,'name':'li'}],
            student:{"id":2,'name':'asdfdsf'},
            page:10
        }
    },
   
        

}
</script>

<style>

</style>
~~~

6. ### v-if判断

   ~~~vue
   <template>
     <div>
    <ul>
    <li v-for="s in stulist" :key="s.id">{{s.name}}
    <p v-if="s.status ==1">正常</p>
    <p v-else-if="s.status ==2">请假</p>
    <p v-else>不正常</p>
    </li>
    {{student.id}}-- {{student.name}}
   
    {{page}}
    </ul>
     
     </div>
   </template>
   
   <script>
   export default {
       data(){
           return{
               stulist:[{"id":1,'name':'zs','status':1},{"id":1,'name':'li','status':2}],
               student:{"id":2,'name':'asdfdsf'},
               page:10
           }
       },
      
           
   
   }
   </script>
   
   <style>
   
   </style>
   ~~~

   ### 6.element ui 

   https://element.eleme.io/#/zh-CN/component/installation

   安装

   ~~~
   npm i element-ui -S
   ~~~

   引入

   在main.js中添加以下内容

   ~~~
   
   import ElementUI from 'element-ui';
   import 'element-ui/lib/theme-chalk/index.css';
   Vue.use(ElementUI);
   
   ~~~

   

![image-20231110093833931](/Users/hanxiaobai/Library/Application Support/typora-user-images/image-20231110093833931.png)

1.创建表

~~~
Card
状态（1正常  2挂失  3退卡）

~~~

2.接口文档

2.1卡片新增工功能

接口地址  http://localhost:8000/card/

请求方式 : POST

参数列表

<table>
  <tr><td>参数名</td><td>是否必输</td><td>描述</td></tr>
  <tr><td>company_name</td><td>是</td><td>小区名，可以重复</td></tr>
  <tr><td>card_code</td><td>是</td><td>卡号必须唯一</td></tr>
</table>

响应列表

<table>
  <tr><td>参数名</td><td>描述</td></tr>
  <tr><td>code</td><td>200成功   10010卡号重复</td></tr>
  <tr><td>mes</td><td>添加后的描述信息</td></tr>
</table>

响应格式

~~~
{"code":200,"mes":"添加成功"}
~~~

2.2搜索分页查询卡片列表

接口地址  http://localhost:8000/card/

请求方式 : GET

参数列表

<table>
  <tr><td>参数名</td><td>是否必输</td><td>描述</td></tr>
  <tr><td>page</td><td>是</td><td>当前页</td></tr>
  <tr><td>name</td><td>否</td><td></td></tr>
  <tr><td>card_code</td><td>否</td><td></td></tr>
</table>

2.3编辑卡片信息接口

接口地址  http://localhost:8000/card/<id>/

请求方式 : put

2.4.更新状态接口

接口地址  http://localhost:8000/card/<id>/

请求方式 : patch

2.3 根据id获取详情接口

接口地址  http://localhost:8000/card/<id>/

请求方式 : get