发送邮件功能

1.settings中的配制

~~~
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.163.com'
EMAIL_PORT = 25
#发送邮件的邮箱
EMAIL_HOST_USER = '18210208326@163.com'
#在邮箱中设置的客户端授权密码
EMAIL_HOST_PASSWORD = 'JZiJ6JbUgzfgt7s3'
#收件人看到的发件人
EMAIL_FROM = 'A公司<18210208326@163.com>'
~~~

2.发送代码

~~~python
from django.core.mail import send_mail  
from llmpro import settings
def send_email_view(mail):  
    subject = '测试邮件主题'  
    message = '这是测试邮件的内容。'  
    from_email = settings.EMAIL_HOST_USER  # 可以是 settings.py 中的 EMAIL_FROM  
    to_email = [mail]  # 收件人邮箱地址列表  
  
    # 发送邮件  
    send_status = send_mail(subject, message, from_email, to_email, fail_silently=False)  
    print(send_status)
    return send_status
    
class CrmManager(APIView):
    def get(self,request):
        # 按客户分组并计算每个客户的总订单金额  
        # now = datetime.now()
        # pre = now - timedelta(days=9)
        # print(pre)
        # cates = Cates.objects.filter(add_time__lt=now,add_time__gt=pre).values('userid').annotate(total_amount=Sum('numbers')).order_by('total_amount')
        # for i in cates:
        #     print(i)
        send_email_view("763005825@qq.com")
        return Response({"code":200}) 

~~~

~~~python
from langchain_community.llms.tongyi import Tongyi
from langchain.agents import initialize_agent, Tool
from langchain.agents import AgentType
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
import json,re

# # 初始化语言模型
llm = Tongyi()

# # 工具函数
def top_users(input: str) -> str:
    # 查询高价值客户
    list1 = [{"id": 3, "name": "王五"}, {"id": 4, "name": "赵六"}]
    return json.dumps(list1)

def active_users(input: str) -> str:
    # 查询近期活跃客户
    return json.dumps([{"id": 3, "name": "王五"}, {"id": 4, "name": "赵六"}])

def send_survey(users: list) -> str:
    # 发送问卷给指定客户
    userlist =json.loads(users)
    for i in userlist:
        print("***")
        print(i['id'])
  
    return "问卷已发送成功"

def collect_responses(input: str) -> str:
    # 收集客户的问卷反馈
    # responses = [{'id': 1, 'name': '张三', 'satisfaction': 4, 'feedback': '服务很好，但价格偏高'}]
    return json.dumps([{'id': 1, 'name': '张三', 'satisfaction': 4, 'feedback': '服务很好，但价格偏高'}])

def analyze_feedback(responses: list) -> str:
    # 使用 RAG 技术分析反馈
    responses_list = json.loads(responses)
   
    feedback_texts = [response["feedback"] for response in responses_list]
    feedback_summary = "\n".join(feedback_texts)
    
    prompt = PromptTemplate(
        input_variables=["feedback_summary"],
        template="请分析以下客户反馈，提取关键信息，包括满意度评分和改进建议:\n{feedback_summary}"
    )
    
    chain = LLMChain(llm=llm, prompt=prompt)
    analysis = chain.run({"feedback_summary": feedback_summary})
    return analysis

# 定义工具
tools = [
    Tool(name="top users", func=top_users, description="查询高价值客户。根据工具的结果返回json"),
    Tool(name="active users", func=active_users, description="查询近期活跃客户"),
    Tool(name="send survey", func=send_survey, description="发送问卷给指定客户"),
    Tool(name="collect responses", func=collect_responses, description="收集客户的问卷反馈"),
    Tool(name="analyze feedback", func=analyze_feedback, description="分析客户反馈")
]


# 初始化代理
agent = initialize_agent(tools, llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION)

# # 查询高价值客户
# res = agent.invoke("查询近期活跃客户")
# print(res)

# # 发送问卷
top_users_data = agent.invoke("查询高价值客户")
print(top_users_data)

# 使用正则表达式匹配JSON对象（这里假设JSON对象之间只有一个逗号分隔，且没有空格）  
json_pattern = r'\{.*?\}'  
matches = re.findall(json_pattern, top_users_data['output'])  
  
# 由于匹配到的JSON对象字符串是独立的，我们需要将它们放入一个数组中（用方括号包围）来形成一个有效的JSON字符串  
# 但在这个例子中，我们直接解析每个JSON对象字符串为Python字典  
customer_list = []  
for match in matches:  
    try:  
        # 解析JSON对象字符串为Python字典  
        customer_dict = json.loads(match)  
        # 将字典添加到列表中  
        customer_list.append(customer_dict)  
    except json.JSONDecodeError:  
        # 如果解析失败，可以打印错误信息或进行其他处理  
        print(f"Failed to decode JSON: {match}")  
  
# 输出结果  
print(customer_list)

# send_survey_result = agent.invoke(f"发送问卷给 {top_users_data}")
# # print(send_survey_result)

# # 收集反馈
# responses = agent.invoke("收集客户的问卷反馈")
# print(responses)

# # 分析反馈
# analysis_result = agent.invoke(f"分析客户反馈 {responses}")
# print(analysis_result)
~~~

### 1.权限模型

acl基于用户的权限管理

~~~
资源表
id  资源名  父id
1   学生管理  0
2   学生积分  1
3    新生排课  1
4....


用户表
id  姓名    年龄  工号    手机号
1    小明    32  


用户资源表
用户id   资源id
1       2
1       4
~~~

rbac基于角色的权限

~~~
资源表
id  资源名  父id
1   学生管理  0
2   学生积分  1
3    新生排课  1
4....


用户表
id  姓名    年龄  工号    手机号   角色id
1    张老师    32                  1
2    李老师                        2

角色表
id  角色名称
1    讲师
2    班主任
3    主任


角色资源表
角色id   资源id
1       2
1       4
2       2
~~~

abac基于属性的权限管理

~~~
p5以上级别在北京访问服务器
~~~

### oa系统项目中加权限管理 

~~~
用户表（admin_user）
id  手机号  姓名  角色id  部门id   
1   1243         1       3
1   1243         2       1

角色表
id  角色名
1   人力资源
2   项目经理 
3   就业指导
4   主任
5   校长

部门表
id  name
1   人工智能
2   短视频
3   总经办

资源表
id  资源名   pid    url
1   权限管理  0
2   用户管理  1      /users
3   角色管理   1     /roles
4   资源管理    1
5   工作流管理   0
6    添加工作    5
7    配制权限    5

角色资源表
角色id   资源id
1         2
1         3
1         4
1         6
1         7

~~~

代码实现

1.创建表，添加测试数据

2.登录功能实现，写一个登录页面

![image-20250613102125783](images/image-20250613102125783.png)

3.写一个登录接口，登录成功后跳转到首页

~~~
手机号、验证码验证
查询用户表
auser=AdminUser.objects.filter()
resource = auser.roles.resouses()
resource=
list1=[{"id":3,'name':"用户管理","pid":1,"pname":'权限管理'},{"id":4,'name':"角色管理","pid":1,"pname":'权限管理'},{"id":6,'name':"添加工作","pid":5,"pname":'工作流管理'}]

list2=[{"id":1,"name":'权限管理',"son":[{"id":3,'name':"用户管理",'url':'/users'},{"id":4,'name':"角色管理"}]},{"id":5,"name":'工作流管理',"son":[{"id":6,'name':"添加工作"}]}]
把list1转换成list2代码实现
把权限列表存入到redis
把菜单返回

~~~

~~~python
def convert_to_tree(list1):
    # 创建一个字典来存储父节点信息
    parent_dict = {}
    
    # 遍历list1，提取父节点和子节点信息
    for item in list1:
        pid = item.get("pid")
        pname = item.get("pname")
        
        # 如果父节点不存在，创建父节点
        if pid not in parent_dict:
            parent_dict[pid] = {
                "id": pid,
                "name": pname,
                "son": []
            }
        
        # 创建子节点
        child_node = {
            "id": item.get("id"),
            "name": item.get("name")
        }
        
        # 将子节点添加到父节点的son列表中
        parent_dict[pid]["son"].append(child_node)
    
    # 将字典转换为列表
    list2 = list(parent_dict.values())
    
    return list2

# 测试转换
list1 = [
    {"id": 3, "name": "用户管理", "pid": 1, "pname": "权限管理"},
    {"id": 4, "name": "角色管理", "pid": 1, "pname": "权限管理"},
    {"id": 6, "name": "添加工作", "pid": 5, "pname": "工作流管理"}
]

list2 = convert_to_tree(list1)
print(list2)

vue调用login接口的时候，返回中处理 localStorage.setIterm('mlist',JOSN.stringfy(res.data.mlist))
~~~



![image-20250613102448098](images/image-20250613102448098.png)

![image-20250613145925541](images/image-20250613145925541.png)

角色配制资源

~~~vue
<template>
人办资源  修改  删除  <el-button plain @click="resouceshow(i.id)">资源配置</el-button>
项目经理
  

  <el-dialog v-model="visible" :show-close="false" width="500">
    <template #header="{ close, titleId, titleClass }">
      <div class="my-header">
        <el-transfer v-model="value" :data="data" />
      </div>
    </template>
    This is dialog content. 
<el-button plain @click="submit()">提交</el-button>


  </el-dialog>
</template>

<script lang="ts" setup>
import { ref } from 'vue'
import { CircleCloseFilled } from '@element-plus/icons-vue'

const visible = ref(false)
const roleid  = ref()

interface Option {
  key: number
  label: string
 
}
  
const resouceshow=(id)=>{
  roleid.value=id
  //发送axios请求获取所有资源，角色已经配制过的资源
  visible.value=true
 
  
}

const submit=()=>{
  axios.post("",data={"roleid":roleid.value,'reslist':value.value})
}

const generateData = () => {
  const data: Option[] = []
  for (let i = 1; i <= 15; i++) {
    data.push({
      key: i,
      label: `Option ${i}`,
     
    })
  }
  return data
}

const data = ref<Option[]>(generateData())
const value = ref([])
</script>

<style scoped>
.my-header {
  display: flex;
  flex-direction: row;
  justify-content: space-between;
  gap: 16px;
}
</style>

~~~

django接口角色添加权限

~~~
roles =Roles.objects.filter(id=roleid).first()
roles.resouse().clear()
roles.resource().add(*reslist)
~~~

中间件中权限认证

~~~
资源表
id  name     pid   url
3   用户管理   1    /users

资源对应的接口表
资源id  接口地址
3       /users
3       /setresource



登录-》登录接口中
AdminUser.roles.resource
查询资源对应的接口表获取到接口地址
r.set(roleid,)

=》页面显示菜单
def  process_request():
     #携带token
     #token是否过期
     #是否退出
     #是否有权限操作
     reslist = r.get(roleid)
     if request.path not in reslist:
        return 401
    
~~~

~~~
申请补卡：  时间   姓名   原因
申请用车：开始时间   结束时间   目的地  事由

workflow
工作流表
id  名称        字段                                                     状态
1   申请补卡   [{"name":"姓名",'types':"str","values":['事假','']},{},{}]


配制角色（哪些人可以使用）

配制审批权限（哪些角色）

~~~

### 1.需求分析 oA系统中的工作流workflow

![image-20251217084213846](/Users/hanxiaobai/Library/Application Support/typora-user-images/image-20251217084213846.png)

工作流系统

~~~
权限管理rbac+组织架构
管理员动态添加工作-》工作流配制使用权限和审批权限-》用户操作-》进入审批流程-》结束

核心业务线
管理员-》添加工作流动态给工作流添加字段-》配制哪些角色可以使用-》哪些角色可以审批
员工-》显示我的工作台-》请假、调休-》选择业务-》显示工作流字段让用户输入，显示审批人列表-》输入请假信息提交-》分配审批人
审批人-》查看任务-》同意、不同意-》更新审批记录-》查询下一审批人-》所有的审批人都同意后任务完成状态
~~~

  ![image-20241125085317898](images/image-20241125085317898.png)

![image-20241125090027170](images/image-20241125090027170.png)

![image-20241125091706798](images/image-20241125091706798.png)

实现流程

~~~
1.创建项目中需要的表
 部门表  id  name
 用户表  id  name  ....       角色id  部门id
 角色表 
 资源表  
 角色资源表  
 工作流表     id  名称  params[{"name":姓名,'types':"string",values:[]}]  状态
 工作流角色表   
 工作流审批表 
 任务表   id  userid  工作流表id   params[{"姓名":"张三"}]   状态  下一审批人
 审批记录表   userid    任务id   时间   状态  理由
 审批人自动审批表  id  工作流id   条件
 
 2.加测试数据
 添加角色：人力总监、员工、主任、校长
 添加资源：工作流管理（菜单）  工作流列表  我的工作台（菜单）  工作台   待我审批（菜单）  审批管理
 添加部门：总经办、人工智能、短视频
 添加用户：张三（人力总监）、小明（员工），小李（主任），小王（校长）
 角色资源表：人力总监（工作流列表） 员工（工作台） 主任、校长（审批管理）
 
 3.人力总监登录
 工作流管理
     工作流列表
4.人力总监登录退出，讲师（小明）登录，
 我的控制台
     我的
             请假申请    调休申请    出差申请
  userid，根据userid查询roleid，查询工作流角色表，返回id name
5.请假申请
   userid\workflowid
   根据workflowid查询workflow表params字段
   获取审批人列表
   根据工作流id查询工作流审批表，角色和等级
   根据userid查询部门id在用户表中
   遍历角色，根据角色id和部门id查询审批人，如果存在放在审批列表中返回，如果不存在根据角色id查询审批人
   
6.将用户输入的请假信息存入任务表{"姓名":"张三","开始时间":"2025-10-=01 9:00"}
任务表  id  userid  workflow_id  params                            next_user(下一操作人)  级别
        1   2          3        {"姓名":"张三","开始时间":"2025-10-=01 9:00"}   6
7.审批人审批
登录——》待我审批
           审批
8.写入审批记录表，查询下一审批人查询工作流权限表，如果存在获取id更新任务表中的next_user和level，如果不存在，任务表的总状态更新成已经完成       
~~~

![image-20251218140243858](/Users/hanxiaobai/Library/Application Support/typora-user-images/image-20251218140243858.png)

[image-20241125093647547](images/image-20241125093647547.png)

![image-20241125093747750](images/image-20241125093747750.png)

![image-20241125093807166](images/image-20241125093807166.png)

管理员动态添加工作流

工作流  配制角色（用户）

工作流 审批配制  第一审批人  第二审批人

用户操作-》登录-》我的菜单-》点击某个菜单-》产生任务-》走任务审批流程

### 项目中的表分析

角色表

<table>
  <tr><td>字段名</td><td>字段类型</td><td>中文名</td><td>描述</td></tr>
  <tr><td>id</td><td>int</td><td>id</td><td>主键自增</td></tr>
  <tr><td>name</td><td>varchar(50)</td><td>角色名</td><td>唯一</td></tr>
</table>
部门表

<table>
  <tr><td>字段名</td><td>字段类型</td><td>中文名</td><td>描述</td></tr>
  <tr><td>id</td><td>int</td><td>id</td><td>主键自增</td></tr>
  <tr><td>name</td><td>varchar(50)</td><td>部门名</td><td>唯一</td></tr>
</table>

用户表

<table>
  <tr><td>字段名</td><td>字段类型</td><td>中文名</td><td>描述</td></tr>
  <tr><td>id</td><td>int</td><td>id</td><td>主键自增</td></tr>
  <tr><td>name</td><td>varchar(50)</td><td>部门名</td><td>唯一</td></tr>
  <tr><td>dept_id</td><td>int</td><td>部门id</td><td>外键关联部门</td></tr>
  <tr><td>role_id</td><td>int</td><td>角色id</td><td>外键关联角色表</td></tr>
</table>

工作流表

<table>
  <tr><td>字段名</td><td>字段类型</td><td>中文名</td><td>描述</td></tr>
  <tr><td>id</td><td>int</td><td>id</td><td>主键自增</td></tr>
  <tr><td>name</td><td>varchar(50)</td><td>名称</td><td>唯一</td></tr>
  <tr><td>params</td><td>text</td><td>参数字段</td><td>json序列化存储[{"f_name":"","f_type":"int","f_desc":""},{"f_name":"","f_type":"int","f_desc":""},{"f_name":"","f_type":"int","f_desc":""},{"f_name":"","f_type":"int","f_desc":""}]</td></tr>
  <tr><td>status</td><td>int</td><td>状态</td><td>1可用  2停用</td></tr>
</table>

工作流权限表

<table>
  <tr><td>字段名</td><td>字段类型</td><td>中文名</td><td>描述</td></tr>
  <tr><td>id</td><td>int</td><td>id</td><td>主键自增</td></tr>
  <tr><td>role_id</td><td>int</td><td>职位id</td><td>外键关联职位表</td></tr>
  <tr><td>workflow_id</td><td>int</td><td>工作流id</td><td>外键关联工作流表</td></tr>
</table>

工作流审批节点配制点(workflow_audit)

<table>
  <tr><td>字段名</td><td>字段类型</td><td>中文名</td><td>描述</td></tr>
  <tr><td>id</td><td>int</td><td>id</td><td>主键自增</td></tr>
  <tr><td>workflow_id</td><td>int</td><td>工作流id</td><td>外键关联工作流表</td></tr>
  <tr><td>role_id</td><td>int</td><td>角色id</td><td>外键关联职位表</td></tr>
  <tr><td>level</td><td>int</td><td>步骤</td><td>1</td></tr>
</table>

任务表

<table>
  <tr><td>字段名</td><td>字段类型</td><td>中文名</td><td>描述</td></tr>
  <tr><td>id</td><td>int</td><td>id</td><td>主键自增</td></tr>
  <tr><td>name</td><td>varchar(30)</td><td>任务名称</td><td></td></tr>
  <tr><td>params</td><td>text</td><td>参数字段</td><td>json序列化存储</td></tr>
  <tr><td>workflow_id</td><td>int</td><td>工作流id</td><td>外键关联工作流表</td></tr>
  <tr><td>userid</td><td>int</td><td>用户id</td><td>外键关联用户表</td></tr>
  <tr><td>next_audit</td><td>int</td><td>下一操作人id</td><td></td></tr>
  <tr><td>task_status</td><td>int</td><td>任务状态</td><td>1新建 2审批中 3完成  4结束</td></tr>
</table>

审批记录表

<table>
  <tr><td>字段名</td><td>字段类型</td><td>中文名</td><td>描述</td></tr>
  <tr><td>id</td><td>int</td><td>id</td><td>主键自增</td></tr>
  <tr><td>task_id</td><td>int</td><td>任务id</td><td>外键关联任务表</td></tr>
  <tr><td>audit_user</td><td>int</td><td>操作人id</td><td></td></tr>
  <tr><td>audit_time</td><td>datetime</td><td>操作时间</td><td></td></tr>
  <tr><td>audit_status</td><td>int</td><td>审核状态</td><td></td></tr>
</table>

### 创建模型类

~~~python
from django.db import models  
  
# 部门模型  
class Department(models.Model):  
    id = models.AutoField(primary_key=True)  # 主键自增，Django默认会为主键字段添加AutoField，所以这一行可以省略  
    name = models.CharField(max_length=50, unique=True)  # 部门名，唯一  
  
    def __str__(self):  
        return self.name  
  
# 职位模型  
class Position(models.Model):  
    id = models.AutoField(primary_key=True)  # 主键自增，可以省略  
    name = models.CharField(max_length=50, unique=True)  # 职位名，唯一  
  
    def __str__(self):  
        return self.name 
      
# 部门模型  
class Roles(models.Model):  
    id = models.AutoField(primary_key=True)  # 主键自增，Django默认会为主键字段添加AutoField，所以这一行可以省略  
    name = models.CharField(max_length=50, unique=True)  # 部门名，唯一  
  
    def __str__(self):  
        return self.name  
  
# 用户模型（注意：通常Django会使用内置的User模型，这里为了匹配您的表结构，我们自定义一个）  
class CustomUser(models.Model):  
    id = models.AutoField(primary_key=True)  # 主键自增，可以省略  
    name = models.CharField(max_length=50, unique=True)  # 注意：这里应该是用户名而不是部门名，为了匹配您的表结构，我们暂时保留  
    dept_id = models.ForeignKey(Department, on_delete=models.CASCADE)  # 部门id，外键关联部门  
    position_id = models.ForeignKey(Position, on_delete=models.CASCADE)  # 职位id，外键关联职位  
   role_id = models.ForeignKey(Roles, on_delete=models.CASCADE) 
  
    def __str__(self):  
        return self.name  
  
# 注意：在实际应用中，建议使用Django的内置User模型，并通过OneToOneField关联自定义信息，而不是完全自定义User模型。  
# 如果您选择使用Django的内置User模型，那么您应该创建一个Profile模型来存储额外的信息，并通过OneToOneField与User模型关联。  
  
# 工作流模型  
class Workflow(models.Model):  
    id = models.AutoField(primary_key=True)  # 主键自增，可以省略  
    name = models.CharField(max_length=50, unique=True)  # 名称，唯一  
    params = models.TextField()  # 参数字段，json序列化存储（注意：Django 3.1及更高版本使用JSONField，否则您可能需要使用TextField并手动处理JSON）  
    status = models.IntegerField(choices=((1, '可用'), (2, '停用')))  # 状态，1可用 2停用  
  
    def __str__(self):  
        return self.name  
  
# 工作流权限模型  
class WorkflowPermission(models.Model):  
    id = models.AutoField(primary_key=True)  # 主键自增，可以省略  
    role_id = models.ForeignKey('Role', on_delete=models.CASCADE)  # 角色id，外键关联角色表（注意：这里假设您有一个Role模型）  
    workflow_id = models.ForeignKey(Workflow, on_delete=models.CASCADE)  # 工作流id，外键关联工作流表  
  
    def __str__(self):  
        return f"{self.role_id.name} - {self.workflow_id.name}"  # 假设Role模型有一个name字段  
  
# 注意：这里缺少Role模型的定义，您需要根据您的需求定义它。  
  
# 工作流审批节点配置模型  
class WorkflowApprovalNode(models.Model):  
    id = models.AutoField(primary_key=True)  # 主键自增，可以省略  
    workflow_id = models.ForeignKey(Workflow, on_delete=models.CASCADE)  # 工作流id，外键关联工作流表  
    roleid_id = models.ForeignKey('Roles', on_delete=models.CASCADE)  # 职位id，外键关联角色表（注意：这里同样假设您有一个Role模型）  
    level = models.IntegerField()  # 步骤  
  
    def __str__(self):  
        return f"{self.workflow_id.name} - Level {self.level}"  # 假设有一个友好的显示格式  
  
# 任务模型  
class Task(models.Model):  
    id = models.AutoField(primary_key=True)  # 主键自增，可以省略  
    name = models.CharField(max_length=30)  # 任务名称  
    params = models.TextField()  # 参数字段，json序列化存储（注意JSONField的使用条件）  
    workflow_id = models.ForeignKey(Workflow, on_delete=models.CASCADE)  # 工作流id，外键关联工作流表  
    userid = models.ForeignKey(CustomUser, on_delete=models.CASCADE)  # 用户id，外键关联用户表（注意：这里使用了自定义的用户模型）  
    next_audit = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, related_name='next_audit_user')  # 下一操作人id，可以为空  
    task_status = models.IntegerField(choices=((1, '新建'), (2, '审批中'), (3, '完成')))  # 任务状态  
  
    def __str__(self):  
        return self.name  
  
# 审批记录模型  
class AuditRecord(models.Model):  
    id = models.AutoField(primary_key=True)  # 主键自增，可以省略  
    task_id = models.ForeignKey(Task, on_delete=models.CASCADE)  # 任务id，外键关联任务表  
    audit_user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)  # 操作人id  
    audit_time = models.DateTimeField(auto_now_add=True)  # 操作时间，自动添加当前时间  
    audit_status = models.IntegerField()  # 审核状态（这里可能需要定义更多的状态选项）  
  
    def __str__(self):  
        return f"{self.task_id.name} - {self.audit_user.name} - {self.audit_time}"  # 假设有一个友好的显示格式
~~~

### 具体实现

~~~~
1.创建以上模型类
2.在资源表中添加数据
 insert into resource values(0,'工作流管理',0);5
 insert into resource values(0,'工作流列表',5);6
 insert into resource values(0,'添加流列表',5);7
 insert into resource values(0,'我的控制台',0);8
 insert into resource values(0,'显示控制台',8);9
 
3.在角色表中添加角色
insert into roles values(0,'人力资源总监');  3
insert into roles values(0,'主任');4
insert into roles values(0,'老师');5
4.在角色资源表中添加数据
insert into role_res values(3,6);
insert into role_res values(3,7);
insert into role_res values(5,9);
5.添加部门
insert into dept values(0,'人工智能');1
insert into dept values(0,'短视频');2

6.添加用户，添加4个，一个是老师，一个是主任，一个人力资源总监
insert into users values(0,123213,aa,'',5,1);#添加老师，5角色，1人工智能
insert into users values(0,123213,aa,'',3,0);#添加人才资源
insert into users values(0,123213,aa,'',4,1);#添加主任
~~~~

登录写一个登录页面

~~~
用人力资源总监登录，左侧显示菜单
工作流管理
    工作流列表
    添加工作流
~~~

vue页面

~~~js
<template>
  <div>
 		名称<input v-model="wname" placeholder="名称">
    <div v-for="(inputSet, index) in inputSets" :key="index">
      <input v-model="inputSet.fieldName" placeholder="字段名">
      字段类型
      <select v-model="inputSet.fieldType">
        <option value="input">输入框</option>
        <option value="select">下拉列表</option>
 <option value="radio">单选</option>
 <option value="checkbox">复选</option>
        <option value="date">日期</option>
      </select>
      <input v-model="inputSet.fieldValue" placeholder="字段值">
    </div>
    <button @click="addInputSet">+</button>
    <button @click="submitData">确定</button>
  </div>
</template>

<script>
import { ref } from 'vue';
import http from '../http'

export default {
  setup() {
    // 存储输入框组数据的数组，每个元素是一个包含字段名和字段类型的对象
    const wid = ref(1)
    const inputSets = ref([{ fieldName: '', fieldType: '',fieldValue: '' }]);

    // 新增一组输入框的方法
    const addInputSet = () => {
      inputSets.value.push({ fieldName: '', fieldType: '',fieldValue: '' });
    };

    // 提交数据的方法，将所有字段名和字段类型组装成JSON
    const submitData = () => {
      const dataToSubmit = inputSets.value.map(inputSet => ({
        fieldName: inputSet.fieldName,
        fieldType: inputSet.fieldType,
        fieldValue: inputSet.fieldValue
      }));
      const params = JSON.stringify(dataToSubmit)
      console.log(JSON.stringify(dataToSubmit));
      http.post("workflow/",{"name":wname,"status":0,"params":params}).then(res=>{

      })
      // 这里可以将JSON.stringify(dataToSubmit) 的结果发送到后端等操作
    };

    return {
      inputSets,
      addInputSet,
      submitData
    };
  }
};
</script>




~~~

#### 5.给工作流配制角色权限

工作流管理 

​      添加工作流

​      工作流列表-》

请假申请     配制审批人   配制角色

~~~
工作流权限表
insert into values(0,1,1)#工作流id  角色id
insert into values(0,1,2)#工作流id  角色id

工作流审批节点配制点
insert into values(0,1,3,1)#工作流id  角色id,第几个审批人
insert into values(0,1,4,1)#工作流id  角色id,第几个审批人
~~~

#### 6.给工作流配制审批流程

![image-20250102092019187](images/1.png)

用户使用工作流

登录-》工作台-》点击工作显示用户有权限的工作流

~~~
1.在登录接口中payload={"userid":1,'exp':'','roleid':1}
2.在中间件获取token，解析token，从token获取roleid,request.roleid=roleid,request.userid=userid
3.显示用户有权限的工作流
wlist = 工作流角色表条件是roleid  
alllist = wlist.wid.query(status=1).all()
4.序列化返回，vue页面展示
~~~

点击“请假申请”进入详情页，携带工作流id

~~~
查询工作流详细信息
查询审批人信息

wid=1
workflow = 工作流表.query(wid).first()
workflow.params
auditlist=[]
审批角色列表=工作流审批表.query(wid=wid).order_by('level')
部门id = 用户表.query(userid=request.userid)
for i in 审批角色列表:
    users = 用户表.query(deptid=部门id,roleid=i)
    if not users:
    	users = 用户表.query(roleid=i)
    auditlist.append(users)
    
return {"params":workflow.params,'auditlist':auditlist}
~~~

#### 7.展示我的工作台

~~~
张三，登录
我的工作台
    工作台-》点击工作台
    查询工作流角色表，多对多关联到工作表，[{"id":1,'name':'信息平台'}]
    
    点击请假申请-》根据id查询工作流表，获取详情属性字段
    审批人列表auditlist=[{"id":'','name':''}]
    查询工作流审批表，orderby排序，获取角色id列表
    查询用户表，获取当前登录用户的部门deptid
    for i rolelist:
        audituser = User .filter(roleid=i,dept=deptid)
        if not audituser:
           audituser = User .filter(roleid=i)
    		auditlist.append()
    
    
~~~



<img src="images/image-20241125093647547.png">

![image-20241125093747750](images/image-20241125093747750.png)

![image-20241125093807166](images/image-20241125093807166.png)

~~~
点击提交
任务表
id  工作流id   name(用户名和工作流名)  属性[{"调休开始时间":"2025-10-01"}]  userid  nextuser   状态

分配审批人


审批记录表
id  任务id  工作流id  审批人id  时间   状态  理由

更新任务表为已经完成状态
~~~

获取工作流字段和审批人

~~~python
class WorkflowManage(APIView):
    def get(self,request):
        userid = request.GET.get('userid')
        wid = request.GET.get('wid')
        #查询工作流表
        workflow = Workflow.objects.filter(id=wid).first()
        params = json.loads(workflow.params)
        params=[{"name":"请假类型","types":'select',"values":["事假","病假"]}]
        #查询审批人
        approvers = Approver.objects.filter(wid=wid).order_by("level").all()
        auditlist=[]
        #角色表中添加一个字段，判断是否同部门  1同部门  0代码不同部门
        for i in approvers:
            roleid = i.roleid_id
            role = Role.objects.filter(id=roleid).first()
            if role.is_same_dept==1:
                dept_id = AdminUser.objects.filter(id=userid).first().dept_id
                auditname = AdminUser.objects.filter(roleid=i.roleid,dept_id=dept_id).first().username
            else:
                auditname = AdminUser.objects.filter(roleid=i.roleid).first().username
            auditlist.append(auditname)
            
        return Response({"params":params,"auditlist":auditlist})
~~~

vue页面显示

~~~vue
<template>
<div>
显示用户输入表单</br>

 <div v-for="(i,index) in workflow">
<p>{{i.name}}
<el-input v-if="i.types == 'input'" v-model="valueslist[index]" />
<select v-if="i.types == 'select'" v-model="valueslist[index]">
<option v-for="v in i.value"  :value="v"> {{v}}</option>
</select>
  <radio v-if="i.types =='radio'"></radio>
 
  
</p>
</div>

审批人</br>
<div v-for="i in audit">
<p>{{i.name}}--></p>
</div>

<el-button @click="add">submit</el-button>
 
</div>
</template>

<script lang="ts" setup>
import {ref,onMounted}  from 'vue'
import {useRoute}  from 'vue-router'
import http from '../http'
const route = useRoute()

const wid = route.query.id

const workflow = ref()
const audit = ref([])

const valueslist=([])


const add=()=>{
 
    var dict = {}
    var data = workflow.value
    for(var i=0;i<valueslist.length;i++){
       
        var key = data[i]['name']
        dict[key]=valueslist[i]
    }
    http.post('addtask/',{"userid":1,'wid':1,'params':dict,"nextuser":audit.value[0]['id']}).then(res=>{
        
    })
}

const getworkflow=()=>{
    http.get('userTask/',{"wid":wid.value,'userid':1}).then(res=>{
        workflow.value = JSON.parse(res.data.params)
        console.log(workflow.value)
        audit.value = res.data.auditlist
    })
}


onMounted(()=>{
    getworkflow()
})
</script>




~~~

提交任务，任务审批

点击提交按钮，在接口中获取用户输入的信息，写入任务表，分配审核人，审批人审批更新审批记录表，最后一个审批人审批完更新任务表中状态为已经完成

~~~
任务表
id  用户id  工作流id  属性（序列化）    下一审批人  审批人级别  状态（1新建  2审核中  3已完成  4取消）
1     1      1  [{"开始时间":'2023',"结束时间":"","类型":"事假"}]    第一个审批人id   1

审核记录表
任务id  审核人id  时间   状态（1通过 2没通过）   理由 

~~~

资源表中添加一个资源审批管理-》等待审批

给主任校长这些角色配制资源审批管理-》等待审批，点击等待审批显示列表

~~~
任务表.query(next_audit=userid).all()

张三请假    2.5   3.8     审批

点击审批，弹出一个框(dialog) 单选是否同意 ，备注  确定按钮，提交到接口中，写入审核记录表
查询下一审批人，查询审批权限表，level》级别，如果存在，更新任务表中的下一审批人和审批人级别。
~~~

#### 8.任务审批流程agent审批

~~~
1.定义模板
工作流id  角色id   条件（小时）
3         3        48


agent节点
1.提交数据，用户点击提交的时候传入Json，写入任务表中，返回任务id
2.分配审批人
传入任务id,通过任务id查询审批表，更新任务表中下一审批人字段，如果有返回，如果没有返回None
3.审批人操作，同意或者不同意
任务id，根据任务id查询下一审批人，计算提示词，更新审批操作记录表
4.更新任务状态
任务id,把任务变成已经完成

~~~



##### 详细步骤

定义审批流程

假设你的审批流程如下：

- 提交请求：用户提交一个审批请求。
- 分配审批者：根据某些规则（如部门、职位等）分配审批者。
- 审批者决策：审批者查看请求并做出决策（批准或拒绝）。
- 更新状态：更新审批请求的状态。

1. 定义审批流程模板
   - 创建一个模板来描述审批流程的各个阶段，包括提交请求、分配审批者、审批者决策和更新状态。
   - 在模板中指定每个阶段需要执行的操作和决策制定的规则。
2. 创建 LangChain Agent
   - 使用 LangChain 提供的工具来创建一个 Agent，该 Agent 将使用你定义的模板来执行审批流程。
   - 配置 Agent 以访问任何必要的外部系统或数据库，以便能够检索审批请求、分配审批者、记录决策和更新状态。
3. 提交审批请求
   - 用户通过某种界面（如 Web 应用程序、API 等）提交审批请求。
   - 该请求被发送到 LangChain Agent 或与之集成的系统。
4. 分配审批者
   - LangChain Agent 根据模板中定义的规则（如部门、职位等）来确定审批者。
   - Agent 可以将审批任务分配给指定的审批者，并通过电子邮件、消息通知或其他方式通知他们。
5. 审批者决策
   - 审批者查看审批请求并做出决策（批准或拒绝）。
   - 他们的决策被发送回 LangChain Agent 或与之集成的系统。
6. 更新状态
   - LangChain Agent 根据审批者的决策来更新审批请求的状态。
   - Agent 可以将状态更新通知给相关的用户或系统。

审批流程

1.任务提交

![image-20241126091401038](images/image-20241126091401038.png)

agent自动审批

添加任务，分配审批人（发邮件提醒）、审批人审批、更新任务 封装成tools

~~~python
from langchain.chains import LLMChain
from langchain_community.llms import Tongyi
from langchain.prompts import PromptTemplate
from langchain.tools import Tool
from langchain.agents import initialize_agent, AgentType
import json

# 定义工具函数（修正函数名和参数问题）
def func1(task):
    #获取用户请假信息，写入任务表
    print(f"收到信息: {json.dumps(task, ensure_ascii=False)}")
    Task.create()
    return "T0001"  # 返回任务ID

def func2(task_id):
    print(f"分配审核人: {task_id}")
    #查询分配审批人，如果存在给审批人发邮件
    #如果不存在，return None
    return "已分配审核人: 财务主管"

def func3(task_id,result,auditid):
    print(f"查询审核状态: {task_id}")
    #写入审批详情表
    return "approved"  # 模拟审核状态为已通过

def func4(task_id, status):
    print(f"更新订单: {task_id} 状态为 {status}")
    return f"任务 {task_id} 已更新为 {status}"

# 创建工具列表
tools = [
    Tool(
        name="func1",
        func=func1,
        description="接收并处理用户提交的任务数据。输入：任务字典，输出：处理后的任务ID"
    ),
    Tool(
        name="func2",
        func=func2,
        description="根据任务ID分配审核人。输入：任务ID，输出：审核人信息"
    ),
    Tool(
        name="func3",
        func=func3,
        description="查询任务的审核状态。输入：任务ID，输出：当前审核状态（如pending, approved, rejected）"
    ),
    Tool(
        name="func4",
        func=func4,
        description="更新任务状态。输入：任务ID和最终状态，输出：任务更新结果"
    )
]

# 初始化LLM
llm = Tongyi()

# 定义用户任务
user_task = {
    "userid":1
    "title": "报销审批",
    "content": "王五，差旅费用5000元，请审批"
}

# 创建提示词模板（完整集成）
prompt_template = """
你是一个专业的工作流处理助手，负责处理报销审批流程。请严格按照以下规则处理用户请求：

1. 处理流程：
   - 第一步：必须调用func1接收任务数据，获取任务ID
   - 第二步：使用func2为该任务分配审核人
   - 第三步：调用func3更新审核状态
   - 第四步：如果没有下一审核人，调用func4更新最终状态

2. 工具说明：
   - func1: 接收任务数据，返回任务ID，输入格式为任务字典
   - func2: 分配审核人，输入为任务ID
   - func3: 更新审核状态，输入为任务ID,审批人id,审核状态
   - func4: 更新最终状态，输入为任务ID和状态(approved/rejected)

3. 注意事项：
   - 必须按顺序调用工具，不能跳过步骤
   - 每次调用工具后需等待返回结果才能进行下一步
   - 最终需返回完整的处理结果，包括任务ID和最终状态

用户当前请求: {input}，获取用户请求调用func1处理，返回任务id，调用func2传入参数为func1返回的结果，func2处理完调用func3，调用func2,根据func2结果，如果结果返回None调用func4更新任务状态，如果不用None调用func3

请根据上述规则处理请求，并输出最终结果。
"""

# 创建带提示词的LLM Chain
llm_chain = LLMChain(
    llm=llm,
    prompt=PromptTemplate(
        input_variables=["input"],
        template=prompt_template
    )
)

# 初始化Agent（使用工具调用链）
agent = initialize_agent(
    tools, 
    llm, 
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)

# 执行工作流
#result = agent.run(f"处理用户报销申请：{json.dumps(user_task, ensure_ascii=False)}")
result =  agent.run(llm_chain.run(input=json.dumps(user_task, ensure_ascii=False)))
print("\n最终结果：")
print(result)
~~~

可优化的点

~~~
1.用户提交任务，分配审核人
#提交任务，返回任务id
taskid = audit_wf("提交任务，数据为:"+json.dumps(mes))
#把任务id写入队列中
rabbitmq
return Response
callback读取任务，分配审核人
#分配审核人
audit_wf("分配审核人，任务id为："+str(taskid))

2.审核人审批
3.更新任务状态
~~~

异步任务

队列

~~~
异步、削峰、解耦   先进先出
创建任务：写入队列
redis list   lpush  rpop,从队列中取出来执行，执行的时候失败
lpushrpop(list1,list2)list1原始队列   list2正在执行的队列
lrange(list1,0,1)  lrem
日志

rabbitmq

~~~



~~~
1.asyncio
2.celery
3.rabbitmq
5.aiohttp
~~~

![image-20241126141909759](images/image-20241126141909759.png)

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

~~~
zset  redis   key  score  value
~~~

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

### 基本使用示例（Python）

**1. 安装依赖**

```bash
pip install pika
```

**2. 生产者代码（发送消息）**

```python
import pika

# 建立连接
connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()

# 声明交换机和队列
channel.exchange_declare(exchange='logs', exchange_type='fanout')
channel.queue_declare(queue='log_queue', durable=True)  # 持久化队列
channel.queue_bind(exchange='logs', queue='log_queue')

# 发送消息
message = "系统启动成功"
channel.basic_publish(
    exchange='logs',
    routing_key='',
    body=message.encode(),
    properties=pika.BasicProperties(
        delivery_mode=2,  # 消息持久化
    )
)

print(f"已发送: {message}")
connection.close()
```

**3. 消费者代码（接收消息）**

```python
import pika

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()

# 声明相同的交换机和队列（确保存在）
channel.exchange_declare(exchange='logs', exchange_type='fanout')
channel.queue_declare(queue='log_queue', durable=True)
channel.queue_bind(exchange='logs', queue='log_queue')

# 消息处理函数
def callback(ch, method, properties, body):
    print(f"收到消息: {body.decode()}")
    ch.basic_ack(delivery_tag=method.delivery_tag)  # 手动确认消息

# 设置消费者
channel.basic_qos(prefetch_count=1)  # 公平调度，避免消息堆积
channel.basic_consume(queue='log_queue', on_message_callback=callback)

print("等待消息中...")
channel.start_consuming()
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
                    host='101.201.225.207',  # 仅主机名或IP，不要协议前缀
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
python order_consumer.py   &
```

代码实现

~~~python
import pika
import json
import time
from threading import Thread
from langchain.chains import LLMChain
from langchain_community.llms import Tongyi
from langchain.prompts import PromptTemplate
from langchain.tools import Tool
from langchain.agents import initialize_agent, AgentType

# RabbitMQ配置
RABBITMQ_HOST = 'localhost'
TASK_QUEUE = 'approval_tasks'
RESULT_QUEUE = 'approval_results'

# 建立RabbitMQ连接
def get_rabbitmq_connection():
    return pika.BlockingConnection(pika.ConnectionParameters(RABBITMQ_HOST))

# 初始化RabbitMQ队列
def init_rabbitmq():
    connection = get_rabbitmq_connection()
    channel = connection.channel()
    channel.queue_declare(queue=TASK_QUEUE, durable=True)
    channel.queue_declare(queue=RESULT_QUEUE, durable=True)
    connection.close()

# 发送消息到RabbitMQ
def send_to_queue(queue, message):
    connection = get_rabbitmq_connection()
    channel = connection.channel()
    channel.basic_publish(
        exchange='',
        routing_key=queue,
        body=json.dumps(message),
        properties=pika.BasicProperties(
            delivery_mode=2,  # 消息持久化
        )
    )
    print(f"已发送消息到队列 {queue}: {message}")
    connection.close()

# 定义工具函数
def func1(task):
    print(f"收到信息: {json.dumps(task, ensure_ascii=False)}")
    task_id = "T0001"  # 实际应用中应该使用唯一ID生成器
    
    # 将任务发送到RabbitMQ队列
    send_to_queue(TASK_QUEUE, {
        "task_id": task_id,
        "task_data": task,
        "step": "pending_assignment"
    })
    
    return task_id

def func2(task_id):
    print(f"分配审核人: {task_id}")
    # 更新队列中的任务状态
    send_to_queue(TASK_QUEUE, {
        "task_id": task_id,
        "step": "assigned",
        "assignee": "财务主管"
    })
    return f"已分配审核人: 财务主管 (任务ID: {task_id})"

def func3(task_id):
    print(f"查询审核状态: {task_id}")
    # 模拟审核状态为已通过
    status = "approved"
    
    # 将审核结果发送到结果队列
    send_to_queue(RESULT_QUEUE, {
        "task_id": task_id,
        "status": status,
        "timestamp": time.time()
    })
    
    return status

def func4(task_id, status):
    print(f"更新订单: {task_id} 状态为 {status}")
    # 发送最终状态到结果队列
    send_to_queue(RESULT_QUEUE, {
        "task_id": task_id,
        "status": status,
        "step": "completed",
        "timestamp": time.time()
    })
    return f"任务 {task_id} 已更新为 {status}"

# RabbitMQ消费者 - 处理任务队列
def task_consumer():
    connection = get_rabbitmq_connection()
    channel = connection.channel()
    
    def callback(ch, method, properties, body):
        task = json.loads(body)
        print(f"\n从队列接收任务: {json.dumps(task, ensure_ascii=False)}")
        
        # 根据任务步骤进行处理
        if task['step'] == 'pending_assignment':
            print(f"写入mysql数据库的任务表")
            func2(task['task_id'])
        
        # 确认消息已处理
        ch.basic_ack(delivery_tag=method.delivery_tag)
    
    # 公平调度 - 确保每个工作进程一次只处理一个任务
    channel.basic_qos(prefetch_count=1)
    channel.basic_consume(queue=TASK_QUEUE, on_message_callback=callback)
    
    print("任务消费者已启动，等待消息...")
    channel.start_consuming()

# RabbitMQ消费者 - 处理结果队列
def result_consumer():
    connection = get_rabbitmq_
    
    connection()
    channel = connection.channel()
    
    def callback(ch, method, properties, body):
        result = json.loads(body)
        print(f"\n从结果队列接收: {json.dumps(result, ensure_ascii=False)}")
        
        # 如果任务已审核，更新最终状态
        if result.get('status') in ['approved', 'rejected'] and result.get('step') != 'completed':
            func4(result['task_id'], result['status'])
        
        ch.basic_ack(delivery_tag=method.delivery_tag)
    
    channel.basic_qos(prefetch_count=1)
    channel.basic_consume(queue=RESULT_QUEUE, on_message_callback=callback)
    
    print("结果消费者已启动，等待消息...")
    channel.start_consuming()

# 创建工具列表
tools = [
    Tool(
        name="func1",
        func=func1,
        description="接收并处理用户提交的任务数据，将任务放入队列。输入：任务字典，输出：处理后的任务ID"
    ),
    Tool(
        name="func2",
        func=func2,
        description="根据任务ID分配审核人，并更新队列状态。输入：任务ID，输出：审核人信息"
    ),
    Tool(
        name="func3",
        func=func3,
        description="查询任务的审核状态，并将结果放入结果队列。输入：任务ID，输出：当前审核状态"
    ),
    Tool(
        name="func4",
        func=func4,
        description="更新任务最终状态，并写入结果队列。输入：任务ID和最终状态，输出：任务更新结果"
    )
]

# 初始化LLM
llm = Tongyi()

# 创建提示词模板（完整集成）
prompt_template = """
你是一个专业的工作流处理助手，负责处理报销审批流程。请严格按照以下规则处理用户请求：

1. 处理流程：
   - 第一步：必须调用func1接收任务数据，获取任务ID
   - 第二步：使用func2为该任务分配审核人
   - 第三步：调用func3查询审核状态
   - 第四步：如果没有下一审核人，调用func4更新最终状态

2. 工具说明：
   - func1: 接收任务数据，返回任务ID，输入格式为任务字典
   - func2: 分配审核人，输入为任务ID
   - func3: 查询审核状态，输入为任务ID
   - func4: 更新最终状态，输入为任务ID和状态(approved/rejected)

3. 注意事项：
   - 必须按顺序调用工具，不能跳过步骤
   - 每次调用工具后需等待返回结果才能进行下一步
   - 最终需返回完整的处理结果，包括任务ID和最终状态

用户当前请求: {input}

请根据上述规则处理请求，并输出最终结果。
"""

# 创建带提示词的LLM Chain
llm_chain = LLMChain(
    llm=llm,
    prompt=PromptTemplate(
        input_variables=["input"],
        template=prompt_template
    )
)

# 初始化Agent时使用自定义提示词
agent = initialize_agent(
    tools,
    llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True,
    agent_kwargs={
        "prefix": prompt_template  # 将提示词模板传入Agent
    }
)

if __name__ == "__main__":
    # 初始化RabbitMQ
    init_rabbitmq()
    
    # 启动消费者线程
    Thread(target=task_consumer, daemon=True).start()
    Thread(target=result_consumer, daemon=True).start()
    
    # 等待消费者启动
    time.sleep(1)
    
    # 定义用户任务
    user_task = {
        "title": "报销审批",
        "content": "王五，差旅费用5000元，请审批"
    }
    
    # 执行工作流 - 使用提示词模板处理
    print("开始处理用户报销申请...")
    result = agent.run(llm_chain.run(input=json.dumps(user_task, ensure_ascii=False)))
    
    print("\n最终结果：")
    print(result)
    
    # 保持程序运行，等待消息处理
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("程序已终止")
    
~~~

rabbitmq在fastapi中的使用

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

在入口文件中配制

~~~python
from views.users import init_rabbitmq_consumer

app = FastAPI()

@app.on_event("startup")
async def startup_event():
    init_rabbitmq_consumer()
~~~



