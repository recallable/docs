~~~
1.应用商城里面可下载的，公司正常运营
2.三端项目
3.项目搭建,fastapi ,git搭建,pingcode
git
新建仓库，主支，把项目提交到主支上，创建2个分支，AB切换写
pingcode
项目经理、产品经理、前端、后端、测试、运维

4.需求设计xmind模块
5.表，数据库字典，接口文档

~~~

### 1.项目开发流程及角色介绍

1. ![image-20241219090448690](images/image-20241219090448690.png)

   需求分析

   旅游.xmind

   ER设计

   ![image-20241219135621580](images/image-20241219135621580.png)

   

   以下是 2025 年主流在线项目管理软件，均支持**直接注册即用**，无需信用卡信息，按功能特点和适用场景分类：

   ## 一、国际通用型（全球用户首选）

   ### 1. Trello（看板式管理）

   - **注册方式**：官网直接注册（邮箱 / Google/Facebook）
   - **免费版**：无限看板 + 卡片，无自动化功能
   - **特点**：极简直观，拖拽式操作，适合个人 / 小团队基础任务管理
   - **官网**：[trello.com](https://trello.com/)

   ### 2. Asana（结构化任务管理）

   - **注册方式**：邮箱注册 / Google 登录
   - **免费版**：最多 10 人团队，基础任务管理
   - **特点**：任务优先级 / 时间线 / 依赖关系，适合项目规划与进度跟踪
   - **官网**：[asana.com](https://asana.com/)

   ### 3. ClickUp（全能型解决方案）

   - **注册方式**：邮箱 / Google/Microsoft 账号
   - **免费版**：**真正免费**（无限任务 + 成员 + 存储空间，无功能限制）
   - **特点**：集任务管理、文档、日历、甘特图、时间追踪于一体
   - **官网**：[clickup.com](https://clickup.com/)（**强烈推荐**）

   ### 4. Notion（知识 + 项目一体化）

   - **注册方式**：邮箱 / Google/Apple 账号
   - **免费版**：个人空间 + 基础模板，适合轻量级项目
   - **特点**：高度自定义，文档与项目无缝结合，知识库强大
   - **官网**：[notion.so](https://notion.so/)

   ### 5. [Monday.com](https://monday.com/)（可视化协作）

   - **注册方式**：邮箱 / Google/Apple 账号
   - **免费版**：14 天试用，之后个人基础功能免费
   - **特点**：界面美观，支持自定义工作流，适合创意团队
   - **官网**：[monday.com](https://monday.com/)

   ## 二、国内首选（本土体验 + 微信生态）

   ### 1. Teambition（阿里旗下）

   - **注册方式**：手机号 / 邮箱 / 微信 / 钉钉账号
   - **免费版**：10 人团队免费，基础任务管理
   - **特点**：与阿里生态深度整合，适合敏捷开发和团队协作
   - **官网**：[teambition.com](https://teambition.com/)

   ### 2. Worktile（通用项目协作）

   - **注册方式**：手机号 / 邮箱注册（支持微信快捷登录）
   - **免费版**：个人版功能完整，适合个人和小团队
   - **特点**：任务 / 日程 / 文件 / 统计一体化，界面简洁易用
   - **官网**：[worktile.com](https://worktile.com/)

   ### 3. 飞书多维表格（字节旗下）

   - **注册方式**：手机号 / 飞书账号（支持微信一键登录）
   - **免费版**：基础功能永久免费，支持无限表格
   - **特点**：类 Excel 操作 + 项目管理能力，与飞书办公套件无缝集成
   - **官网**：[www.feishu.cn](https://www.feishu.cn/)（点击 "多维表格"）

   ### 4. 简道云（零代码平台）

   - **注册方式**：手机号 / 微信 / 钉钉账号
   - **免费版**：基础功能 + 部分模板免费试用
   - **特点**：无需编程，可自定义项目管理流程，适合业务流程定制
   - **官网**：[jiandaoyun.com](https://jiandaoyun.com/)

   ### 5. 伙伴云（数据协作平台）

   - **注册方式**：手机号 / 微信 / 钉钉账号
   - **免费版**：基础功能永久免费，支持 10 人团队
   - **特点**：数据可视化 + 项目管理 + 流程审批，适合中小企业
   - **官网**：[huoban.com](https://huoban.com/)

   ## 三、研发项目专用（技术团队优选）

   ### 1. Jira（敏捷开发）

   - **注册方式**：Atlassian 账号（邮箱注册）
   - **免费版**：10 人以下团队永久免费，适合小型开发团队
   - **特点**：缺陷跟踪 / 冲刺管理 / 报表统计，软件开发行业标准
   - **官网**：[atlassian.com/software/jira](https://www.atlassian.com/software/jira)

   ### 2. PingCode（国产研发管理）

   - **注册方式**：手机号 / 邮箱 / 微信账号
   - **免费版**：25 人以下团队永久免费，功能完整
   - **特点**：需求管理 / 迭代规划 / 缺陷跟踪，国产替代 Jira 首选
   - **官网**：[pingcode.com](https://www.pingcode.com/)

   ### 3. TAPD（腾讯敏捷平台）

   - **注册方式**：微信 / QQ / 企业微信账号
   - **免费版**：基础功能永久免费，支持标准敏捷流程
   - **特点**：与腾讯生态深度集成，适合互联网产品开发
   - **官网**：[tapd.cn](https://www.tapd.cn/)

   ## 四、极简轻量型（个人 / 临时项目）

   ### 1. 石墨文档项目管理

   - **注册方式**：手机号 / 微信 / QQ 账号
   - **免费版**：基础协作功能永久免费
   - **特点**：文档 + 表格 + 任务一体化，轻量化项目管理
   - **官网**：[shimo.im](https://shimo.im/)（点击 "新建"-"项目管理"）

   ### 2. 腾讯文档项目

   - **注册方式**：微信 / QQ 账号
   - **免费版**：完全免费，无功能限制
   - **特点**：极简任务管理，适合临时项目和团队协作
   - **官网**：[docs.qq.com](https://docs.qq.com/)（点击 "新建"-"项目管理"）

   ### 3. MeisterTask（看板爱好者）

   - **注册方式**：邮箱 / Google/Facebook 账号

   - **免费版**：基础看板 + 有限任务，适合个人使用

   - **特点**：美观界面 + 流畅操作，专注看板管理

   - **官网**：[meistertask.com](https://meistertask.com/)

     

   ### 数据字典

   1.用户模块

   用户表(users)

   <table>
     <tr><td>字段名</td><td>字段类型</td><td>中文名</td><td>约束</td></tr>
     <tr><td>mobile</td><td>varchar(11)</td><td>手机号</td><td>唯一</td></tr>
     <tr><td>sex</td><td>enum</td><td>性别</td><td></td></tr>
   </table>
   2.订单模块

   订单表（orders）

   

   1.找一个项目，xmind功能

   2.er图项目中有哪些表以及表关系

   3.数据库字典

   

   

   

   接口文档

   1.用户模块

   获取图片验证码

    <table>
       <tr><td>接口地址</td><td></td></tr>
       <tr><td>请求方式</td><td></td></tr>
       <tr><td>参数</td><td></td></tr>
       <tr><td>响应</td><td></td></tr>
     </table>

   发送短信验证码

1. 下载项目git

   本地分支：账号创建一个分支，开发分支 

   测试分支

   部署分支

   ~~~
   git clone  
   git branch  
   ~~~

   conda虚拟环境

2.项目开发流程

项目管理软件：禅道 自己公司搭建的内部平台

用户管理

项目管理

​     创建项目

​     项目列表   人员

角色管理

​     开发

​     测试

​     运维。。。

资源管理

​    添加用户

​    订单列表

​    bug管理



### 1.项目中的角色

https://www.axureshop.com/ys/2173349

### 2.功能模块

![image-20241022101401787](images/40.png)



![image-20241022140154226](images/image-20241022140154226.png)



### 3.数据库字典

### 用户模块

#### 用户表（users）

<table>
  <tr><td>字段名</td><td>字段类型</td><td>中文名</td><td>描述</td></tr>
  <tr><td>id</td><td>int</td><td>ID</td><td>主键自增</td></tr>
  <tr><td>mobile</td><td>char(11)</td><td>手机号</td><td>唯一</td></tr>
  <tr><td>username</td><td>char(50)</td><td>用户名</td><td>唯一</td></tr>
  <tr><td>passwd</td><td>char(200)</td><td>密码</td><td>加密</td></tr>
  <tr><td>types</td><td>char(11)</td><td>类型</td><td>1普通会员  2vip</td></tr>
</table>
#### 密码记录表

<table>
  <tr><td>字段名</td><td>字段类型</td><td>中文名</td><td>描述</td></tr>
  <tr><td>id</td><td>int</td><td>ID</td><td>主键自增</td></tr>
  <tr><td>userid</td><td>char(11)</td><td>手机号</td><td>外键关联用户表</td></tr>
  <tr><td>old_pass</td><td>char(50)</td><td>用户名</td><td>唯一</td></tr>
  <tr><td>new_pass</td><td>char(200)</td><td>密码</td><td>加密</td></tr>
  <tr><td>u_time</td><td>char(11)</td><td>类型</td><td>1普通会员  2vip</td></tr>
</table>

#### 三方登录表（sflogin）

<table>
  <tr><td>字段名</td><td>字段类型</td><td>中文名</td><td>描述</td></tr>
  <tr><td>id</td><td>int</td><td>ID</td><td>主键自增</td></tr>
  <tr><td>userid</td><td>int</td><td>用户id</td><td>外键关联用户表</td></tr>
  <tr><td>uid</td><td>char(50)</td><td>三方平台的id</td><td></td></tr>
  <tr><td>types</td><td>char(11)</td><td>类型</td><td>weixin  weibo  qq  dingding</td></tr>
</table>


### 4.接口文档

1.授权接口login

项目地址：http://localhost:8000/v1/

2.用户模块

1.获取短信验证码

<table>
  <tr><td>请求地址</td><td>/mobilecode</td></tr>
  <tr><td>请求方式</td><td>post</td></tr>
  <tr><td>参数</td><td>{"mobile":'12332'}</td></tr>
  <tr><td>响应</td><td>{"code":200},10010手机号格式不正确</td></tr>
</table>


2.登录接口

<table>
  <tr><td>请求地址</td><td>/login</td></tr>
  <tr><td>请求方式</td><td>post</td></tr>
  <tr><td>参数</td><td>{"mobile":'12332',"code":'123'}</td></tr>
  <tr><td>响应</td><td>{"code":200,"userid":1,'token':'asfsdf.asfdsf.asdf'}</td></tr>
</table>
3.三方登录接口->获取跳转的url地址

<table>
  <tr><td>请求地址</td><td>/sfurl</td></tr>
  <tr><td>请求方式</td><td>get</td></tr>
  <tr><td>参数</td><td>{"types":'dingding'}</td></tr>
  <tr><td>响应</td><td>{"code":200,"url":'http://dingding.com/asfsdf'}</td></tr>
</table>
4.回调接口

<table>
  <tr><td>请求地址</td><td>/callback</td></tr>
  <tr><td>请求方式</td><td>get</td></tr>
  <tr><td>参数</td><td>{}</td></tr>
  <tr><td>响应</td><td>{"code":"23424234234asf"}</td></tr>
</table>



4.实名认证接口

### 5.在gitee上新建一个仓库, 

### 本地： git clone 下载

Django-admin startproject education

### 搭建项目创建模型类

  用django搭建，settings中的配制

  在项目主目录下新建一个tools文件夹，在tools下封装工具

   Jwt、redis

 创建模型类迁移

My_vue_pro

git add .

git commit -m 'init'

git push



![image-20241119085052376](images/image-20241119085052376.png)



![image-20241119094641746](images/image-20241119094641746.png)

数据库字典

服务表(service)

<table>
  <tr><td>字段名</td><td>字段类型</td><td>中文名</td><td>备注</td></tr>
  <tr><td>id</td><td>int</td><td>id</td><td>主键自增</td></tr>
  <tr><td>title</td><td>varchar</td><td>名称</td></td><td>非空唯一</td></tr>
  <tr><td>params</td><td>text</td><td>属性</td></td><td></td></tr>
</table>





vant 地址

https://vant-ui.github.io/vant/#/zh-CN