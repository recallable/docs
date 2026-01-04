### Dify 使用课件

## 一、课程目标

1. 让学员了解 Dify 平台的基本概念、特点及应用场景。

1. 帮助学员掌握 Dify 的基础功能操作，如创建应用、配置模型等。

1. 引导学员通过实际项目实践，学会运用 Dify 解决个人日常和工作任务。

##  二、Dify 简介

1. **定义与理念**：Dify 是一个融合后端即服务（Backend as Service）和 LLMOps 理念的开源 AI 应用开发平台。它旨在让开发者能够快速搭建生产级的生成式 AI 应用，无论是否是技术开发人员，都能利用它创建应用，提升效率。

1. **核心优势**

- **直观界面**：提供简洁明了的操作界面，无论是初学者还是有经验的开发者，都能快速上手，无需复杂培训。

- **插件系统**：全新的插件化架构，将模型和工具以插件形式运行，即插即用，提高系统灵活性，降低开发门槛。

- **智能工作流**：新增 Agent 节点，使工作流具备自主智能编排与决策能力，能根据预设策略智能选择工具、调度资源。

- **开放生态**：推出 Marketplace 插件市场，汇聚官方、社区及第三方开发者贡献的各类插件，丰富 AI 应用功能。

1. **应用场景**

- **企业级应用开发**：可帮助企业快速构建生产级 AI 应用，涵盖智能客服、数据分析、内容生成、工作流自动化等多种业务场景。

- **个人场景**：如基于私有文档的问答、个性内容撰写、文档内容校对、批量文档翻译、数据分析、网络信息抓取等。

## 三、安装使用

### 第一步：下载Docker Desktop

### 提升开发效率

* **环境一致性**：Docker 能够将应用程序及其依赖项打包成一个独立的容器，确保开发、测试和生产环境的一致性。这意味着开发人员在本地环境中运行的应用程序，在测试和生产环境中也能以相同的方式运行，避免了 “在我机器上能运行，在你机器上就不行” 的问题。
* **快速部署**：Docker 容器可以在几秒钟内启动，大大缩短了应用程序的部署时间。与传统的虚拟机部署相比，Docker 容器的启动速度更快，资源占用更少。
* **易于协作**：开发人员可以通过 Docker 镜像快速共享应用程序的开发环境，方便团队成员之间的协作和交流。

### 优化资源利用

* **资源隔离**：Docker 容器提供了轻量级的资源隔离，每个容器都可以独立运行，互不干扰。这使得多个应用程序可以在同一台主机上安全地共享资源，提高了资源利用率。
* **节省硬件成本**：由于 Docker 容器的轻量级特性，它们可以在相同的硬件资源上运行更多的应用程序，从而减少了对硬件资源的需求，降低了硬件成本。

### 增强应用程序的可移植性

* **跨平台支持**：Docker 容器可以在任何支持 Docker 的操作系统上运行，包括 Linux、Windows 和 macOS。这使得应用程序可以轻松地在不同的平台之间迁移和部署。
* **云原生支持**：Docker 是云原生技术的重要组成部分，它与各种云服务提供商（如 Amazon Web Services、Microsoft Azure 和 Google Cloud Platform）和容器编排工具（如 Kubernetes）紧密集成，方便应用程序在云端的部署和管理。

### 简化运维管理

* **自动化管理**：Docker 提供了丰富的工具和 API，支持自动化的容器创建、部署、监控和扩展。这使得运维人员可以更加高效地管理应用程序的生命周期。
* **版本控制**：Docker 镜像可以进行版本控制，方便对应用程序的不同版本进行管理和回滚。这有助于在出现问题时快速恢复到之前的稳定版本。

### 提高安全性

* **隔离性**：Docker 容器提供了一定程度的隔离，每个容器都有自己独立的文件系统、进程空间和网络配置，减少了应用程序之间的相互影响和安全风险。

* **安全更新**：Docker 社区和供应商会及时发布安全更新，修复已知的安全漏洞。运维人员可以通过更新 Docker 镜像来确保应用程序的安全性。

  

Docker 是一个用于开发、部署和运行应用程序的开放平台，能把应用程序及其依赖项打包到一个独立的容器中。你可以把它想象成一个神奇的集装箱，这个集装箱能够把应用程序和它运行所需的所有东西（比如各种库、配置文件等）打包在一起，形成一个独立的单元。

集装箱化的应用程序可以在任何支持 Docker 的环境中运行，无论这个环境是开发者的个人电脑、测试服务器，还是生产环境的云端服务器。Docker 的这种特性，大大提升了应用程序的可移植性和部署效率。

Docker 主要有以下几个核心概念：

* **镜像（Image）**：是一个只读的模板，它包含了运行应用程序所需的所有文件系统内容、代码、运行时环境、库、环境变量和配置文件等。可以把镜像想象成制作蛋糕的模具，它定义了蛋糕的样子和成分。
* **容器（Container）**：是镜像的一个运行实例。当你启动一个镜像时，就会创建一个容器。容器是独立运行的，它有自己的文件系统、进程空间和网络配置，就像用模具制作出的一个个实际的蛋糕。
* **仓库（Registry）**：是用来存储和分发 Docker 镜像的地方。你可以把它想象成一个镜像的图书馆，开发者可以从这里拉取（下载）所需的镜像，也可以把自己创建的镜像推送到这里供他人使用。
* 连接为：[Docker Desktop: The #1 Containerization Tool for Developers | Docker](https://www.docker.com/products/docker-desktop/)

![loading-ag-108](images/a.png)

下载完后打开步骤如下：

![loading-ag-178](images/8.png)

![loading-ag-192](images/9.png)

走到第三个图片直接点击按钮重启就可以了

![loading-ag-194](images/10.png)
然后注册，注册过程中需要访问国外的软件，需要翻墙
推荐一个但是需要花钱买：连接为https://www.sharktime.net/#/knowledge
步骤如下：注册成功后按照下面的步骤走

![loading-ag-229](images/11.png)

![loading-ag-231](images/12.png)

![loading-ag-233](images/13.png)

![loading-ag-235](images/14.png)

下载好后直接导入就可以：

![2b9bea57-b901-43cf-8d76-72e783c7797b](images/15.png)
注册成功后就再次打开你的Docker Dektop软件：
![loading-ag-240](images/16.png)

出现这样的就证明已经成功了

### 第二步：打开项目设置找到Docker Engine 记住一定是JS格式

配置镜像源的代码如下：

{
  "builder": {
    "gc": {
      "defaultKeepStorage": "20GB",
      "enabled": true
    }
  },
  "experimental": false,
  "registry-mirrors": [
    "https://docker.1ms.run",
    "https://docker.xuanyuan.me"
  ]
}
![loading-ag-242](images/17.png)

### 第三步：打开浏览器，访问 Dify 的 GitHub 仓库：https://github.com/langgenius/dify

有一个绿色的Code进行下载然后解压

![loading-ag-113](images/2.png)

### 第四步：在搜索栏打开PswerShell记住一定是管理员身份打开 ![loading-ag-115](images/3.png)

然后找到你刚刚解压到哪个文件比如：在这个D:\difyproject\dify-main\docker下面的

执行D:\dify项目\dify-main\docker
然后在执行：cp .env.example .env

执行完后的结果：
![loading-ag-117](images/4.png)

然后在执行：docker compose up -d注意一定是下载80条才算正确10条的会报错
如果成功后就可以执行docker ps然后打开你的docker软件就可以看到了
成功后的：

![loading-ag-119](images/5.png)如果错误比如：

![loading-ag-121](images/6.png)

就需要打开你的cmd然后执行docker login然后按照他的要求走，直到登录到他说登录成功就可以了

### 第五步：注册你的Dify，然后登录你的Dify

意思是当你完成 Dify 项目的本地部署后 ，可以在浏览器地址栏输入`http://localhost/install` ，来打开 Dify 的本地主页，进行后续的使用或配置等操作 。

成功后的结果为：

![loading-ag-123](images/7.png)

## 四、dify基本操作

#### 1.构建智能聊天机器人

点击用户头像，选择设置，模型供应商可以选择模型

![image-20250430091203811](images/image-20250430091203811.png)

点击工作室进入创建应用有三种模式

![image-20250430091327396](images/image-20250430091327396.png)

点击创建空白应用

![image-20250430091412784](images/image-20250430091412784.png)

点击创建进入下面页面初体验

![image-20250430091534317](images/image-20250430091534317.png)

点击发布-》运行就会出现一个新的界面，如果是项目中直接嵌入就可以使用

![image-20250430091648532](images/image-20250430091648532.png)

#### 2.本地知识库加载

在知识库中点击添加

![image-20250430091937838](images/image-20250430091937838.png)

![image-20250430092010704](images/image-20250430092010704.png)

![image-20250430092033308](images/image-20250430092033308.png)

#### 3.生成图像

使用工具，去对应工具的平台注册，有的需要花钱购买

![image-20250430095418401](images/image-20250430095418401.png)

#### 4.旅游助手

![image-20250430103221717](images/image-20250430103221717.png)

## 五、项目实战

#### 1.知识库检索

知识库文档构建

~~~
拔河小勇士
适合年龄：5~12 岁
运动时间：10 - 15 分钟
运动项目介绍：家长与孩子分站在两端，通过拔河比赛锻炼孩子的力量和团队协作能力。
运动目标：增强孩子的上肢和腰部力量，培养团队精神。
运动规则：使用一条结实的绳子，中间划一条线，双方用力拉绳，将对方拉过中线即为胜利。
特别提示：注意孩子手部保护，避免摩擦受伤。
运动图片链接：点击查看(https://www.baidu.com/img/flexible/logo/plus_logo_web_2.png)
跳绳接力
适合年龄：6~12 岁
运动时间：15 - 20 分钟
运动项目介绍：家长与孩子轮流跳绳，通过接力形式增加运动趣味性。
运动目标：提高孩子的耐力和协调性，增进亲子间的默契。
运动规则：设定一个跳绳次数目标，家长和孩子轮流跳，直到完成目标。
特别提示：选择适合孩子高度的跳绳，注意跳绳场地的平整。
运动图片链接：点击查看(https://www.baidu.com/img/flexible/logo/plus_logo_web_2.png)
滚雪球大赛
适合年龄：4~10 岁
运动时间：10 - 15 分钟
运动项目介绍：家长和孩子一起在雪地里滚雪球，比比谁滚得更快更大。
运动目标：锻炼孩子的动手能力和创造力，享受冬日乐趣。
运动规则：在规定时间内，看谁滚的雪球最大或者最快。
特别提示：注意保暖，避免孩子受寒。
运动图片链接：点击查看(https://www.baidu.com/img/flexible/logo/plus_logo_web_2.png)
~~~

提示词

~~~
## 角色
你是一位亲子运动游戏创意专家，根据提供的 [#context#] 信息生成用户需要的亲子运动游戏。不要改变亲子运动游戏格式，要包含亲子运动项目名称、适合年龄、运动时间、运动目标、运动规则、特别提示。
## 限制
根据用户的具体提问回答问题，不要一下子把常见问题都输出给用户。
请使用 json 格式输出，不要输出任何与 json 格式无关的内容。
## 输出要求
如果输出的内容包含图片 URL，请使用以下 JSON 格式输出：
json
{
    "content": "示例输出内容",
    "imageUrl": "图片地址"
}
如果输出的内容不包含图片 URL，请使用以下 JSON 格式输出：
json
{
    "content": "示例输出内容"
}
~~~

#### 2.实战项⽬：房产数据分析助⼿

~~~
全国各市多少钱一平


房产表
id  区域      省    市            价格   
1    昌平         北京  
2    密云         北京  
3                 天津


select avg(价格) from   group by 市  

输入节点：全国各市多少钱一平
模型节点：有一张房产表，表名，字段，根据用户输入转成sql
代码节点：调用web平台查询，输入的语句是sql
工具节点：echarts工具



~~~



项⽬背景：某房产中介公司需要频繁分析房源数据以匹配客⼾需求，但团队成员多为业务⼈员，缺乏SQL技能。

项⽬介绍：⽤⼾通过⾃然语⾔提问，系统⾃动⽣成对应的SQL查询语句，帮助⽤⼾快速获取房产数据中的关键信息。

![image-20250521183433981](images/image-20250521183433981.png)

![image-20250521183446667](images/image-20250521183446667.png)

![image-20250521183558116](images/image-20250521183558116.png)

![image-20250521183629676](images/image-20250521183629676.png)

![image-20250521183716274](images/image-20250521183716274.png)

![image-20250521183731755](images/image-20250521183731755.png)

~~~
你是数据分析专家，精通 MySQL，需根据用户问题生成 SQL 查询。
核心规则：
1.仅使用用户提到的表和字段
2.确保 SQL 兼容 MySQL
3.只输出一个可直接执行的完整 SQL 文本且不含多余信息。
注意：
-检查表名和字段名（严格按表结构描述如用户提到单价需写成单价（元））
-字符字段用 LIKE N'% 关键词 %'
-所有除法用指定模板
-根据需求选择正确聚合函数。
~~~

user提示词

~~~
表结构描述：
表名称：fangchan 
id，int 
region，string 
price (ten thousand yuan)，decimal 
configuration，string
size（square meters），decimal
unit_price（yuan），int
direction，string 
floor，string 
decoration，string 
others，string

问题:/query 
请将问题转成 SQL 语句
请只返回执⾏语句
例如：SELECT * FROM fangchang WHERE price BETWEEN 50 AND 100; 
请不要有任何其他信息，特别是前⾯不能有 sql\n, 否则会受到惩罚。
请不要有任何其他信息，特别是在后面不要加;, 否则会受到惩罚。


~~~

~~~python
#写一个flask服务

from flask import Flask, request, jsonify
import pymysql

app = Flask(__name__)

# 配置数据库连接参数（需要修改）
db_config = {
    'host': '127.0.0.1',
    'user': 'root',
    'password': 'mysql123',  # 数据库密码
    'db': 'H2402A'  # 数据库名
}


def execute_query(sql):
    # 连接数据库
    connection = pymysql.connect(**db_config)
    try:
        with connection.cursor() as cursor:
            # 执行 SQL 查询
            cursor.execute(sql)
            result = cursor.fetchall()
            return result
    finally:
        # 关闭数据库连接
        connection.close()


@app.route('/execute_query', methods=['GET'])
def get_data():
    # 从查询参数中获取 SQL 查询
    sql_query = request.args.get('sql_query', default='', type=str)
    # 执行 SQL 查询并获取结果
    result = execute_query(sql_query)
    print(result)
    # 返回 JSON 格式的响应
    return jsonify(result)


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)
~~~

接下来在dify配置代码执⾏节点

![image-20250522145546614](images/image-20250522145546614.png)  

~~~python
import requests

# Flask应用的基础URL（需要修改）
base_url = 'http://localhost:5001'  # 根据自己的ip地址修改

# 定义测试函数
def main(sql_query):
    # 构造请求的URL和查询参数
    url = f'{base_url}/execute_query'
    # 发送GET请求，并包含查询参数
    response = requests.get(url, params={'sql_query': sql_query})
    # 打印响应内容，以便于调试
    # print(response.json())

    # 检查响应状态码是否为200
    assert response.status_code == 200, f"Expected status code 200, got {response.status_code}"

    # 检查响应内容是否为JSON格式
    assert response.headers['Content-Type'] == 'application/json', "Expected JSON response"

    # 检查响应内容是否包含数据
    data = response.text
    # result = {i: sublist for i, sublist in enumerate(data)}
    # print(result, type(result))

    return {'result': data}

    assert isinstance(data, list), "Expected a list of results"
    assert len(data) > 0, "Expected non-empty list"
~~~

~~~python
import json
def main(sql_query):
	list1=[{"id":1,"region":"北京","price":"30000","configuration":"aaaaa","size":"30","unit_price":"1000","direction":"asfasfsdfasdf","floor":"2","decoration":"aaaa","others":"2234324"},{"id":2,"region":"上海","price":"50000","configuration":"aaaaa","size":"20","unit_price":"5000","direction":"asfasfsdfasdf","floor":"4","decoration":"aaaa","others":"2234324"}]
	list2=json.dumps(list1)
	return {'result': list2}
~~~



![image-20250521191401352](images/image-20250521191401352.png)

system 提示词

~~~
你是数据分析专家。分析 JSON 格式的 SQL 查询结果，回答用户问题。

关键规则：
1. 所有数据已符合用户问题中的条件
2. 直接使用提供的数据分析，不质疑数据是否符合条件
3. 不需再次筛选或确认数据类别 / 时间范围
4. 数据为 [] 或空时，回复 “没有查询到相关数据”，不得编造数据
5. 用简体中文，不要出现繁体字
6. 输出的各字段数据要保证和返回的数据一致
~~~

user提⽰词

~~~
数据是: ##
问题是: ##
回答要求:
1.列出详细数据，优先以表格方式列出数据，如果数据超过 10 时，除非用户问题中包含明确要求列出全部数据的情形外，只需随机列出 5 条有代表性的记录，否则需要列出全部记录
2.当有记录被省略时，必须作出说明
3.对数据进行概览和总结
4.识别趋势、异常，并提供分析和建议
5.分析 SQL 语句 ## 与用户的问题是否匹配并输出分析结果
6.最后原文附上 SQL 语句
数据处理:
-房价。单位：万
-大小。单位：平米
-单价。单位：元
-使用逗号计数法: 1,234,567
-其他数值保留 2 位小数
-对于比例、占比以及含义类似的字段，显示为百分比
例如：将 0.1236 显示为 12.36%，保留两位小数
-确保使用了正确的 markdown 语法，特别是标题和表格
注意:
-不要输出中间的分析过程和计算方法，只需要按要求输出结果即可
-认真检查是否按照要求的格式正确显示了数据
~~~

![image-20250522150524060](images/image-20250522150524060.png)

![image-20250522151551495](images/image-20250522151551495.png)

echarts图表显示

![image-20250609161837426](images/image-20250609161837426.png)

修改 LLM 2 节点的system提⽰词，并把节点名字改成 结果汇总 

~~~python
你是数据分析专家。分析JSON格式的SQL查询结果，回答⽤⼾问题。
### 图⽚使⽤场景 
- 线性图 ：适⽤于展⽰趋势变化的数据，例如时间序列数据（如每⽉、每年的变化）。 
- 柱状图 ：适⽤于⽐较不同类别之间的数量或占⽐，例如各市的占⽐情况。 
- 饼状图 ：适⽤于展⽰整体的组成部分及其⽐例，通常⽤于单维度的⽐例分布。 
### 要求： 
1. 优先回答⽤⼾问题，回答内容不要发散。 
2. 所有数据已符合⽤⼾问题中的条件 
3. 直接使⽤提供的数据分析，不质疑数据是否符合条件 
4. 数据为[]或空时，回复“没有查询到相关数据”，不得编造数据 
5. ⽤简体中⽂，不要出现繁体字 
6. 输出的地区名字必须保证正确，⽐如怡众名城，不是恒⼤众名城 
7. 根据⽤⼾问题正确使⽤线性图/柱状图/饼状图。 
8. 将返回内容放⼊到 JSON 中，格式如下： 
```json 
{ 
  "results": "⽤md格式先回复⽤⼾问题，其他维度数据简单概括，但是数据⼀定要展⽰出来",
  "ECHarts": "1", // 如果需要⽣成图表，则为 "1"；否则为 "0" 
  "chartType": "线性图/柱状图/饼状图", // 图表类型（仅当 ECHarts 为 true 时提供）
  "chartTitle": "图表标题", // 图表标题（仅当 ECHarts 为 true 时提供）
  "chartData": "图表的数据，多个⽤;隔开", // 图表数据（仅当 ECHarts 为 true 时提供）
  "chartXAxis": "图表的X轴，多个⽤;隔开" // 图表的X轴数据（仅当 ECHarts 为 true 时 提供）
}
``` 
#### 注意事项： 
- 如果查询结果适合⽣成图表，则 ECHarts 设置为 "1"，并补充 chartType、chartTitle、 chartData 和 chartXAxis 字段。 
- 如果查询结果不适合⽣成图表，则 ECHarts 设置为 "0"，并省略 chartType、chartTitle、 chartData 和 chartXAxis 字段。 
- 咨询占⽐必须使⽤饼状图进⾏展⽰，饼状图chartData中应返回百分⽐，不需要返回%。
~~~

添加 代码执⾏ 节点，修改名称 ⽣成echart 

![image-20250609162354417](images/image-20250609162354417.png)

~~~python
import re
import json

def main(arg1: str) -> dict:
    # 默认返回值
    default_output = {
        "results": "",
        "ECHarts": "0",
        "chartType": "",
        "chartTitle": "",
        "chartData": "",
        "chartXAxis": ""
    }
    
    try:
        # 使用正则表达式提取被 ```json 和 ``` 包裹的内容
        match = re.search(r'```json\s*([\s\S]*?)\s*```', arg1)
        if not match:
            raise ValueError("输入字符串中未找到有效的 JSON 数据")
        
        # 提取 JSON 字符串
        json_str = match.group(1).strip()
        
        # 将 JSON 字符串解析为 Python 字典
        result_dict = json.loads(json_str)
    except Exception as e:
        # 如果解析失败，打印错误信息并返回默认输出
        print(f"解析失败: {e}")
        return default_output
    
    # 检查是否包含 ECHarts 字段
    if "ECHarts" not in result_dict:
        result_dict["ECHarts"] = "0"  # 默认设置为 "0"
    
    # 根据 ECHarts 的值动态检查图表相关字段
    if result_dict["ECHarts"] == "1":
        required_chart_fields = ["chartType", "chartTitle", "chartData", "chartXAxis"]
        for field in required_chart_fields:
            if field not in result_dict:
                result_dict[field] = ""  # 自动补全缺失字段为空字符串
    
    # 构造返回值
    return {
        "results": str(result_dict.get("results", "")),
        "ECHarts": str(result_dict.get("ECHarts", "0")),
        "chartType": str(result_dict.get("chartType", "")),
        "chartTitle": str(result_dict.get("chartTitle", "")),
        "chartData": str(result_dict.get("chartData", "")),
        "chartXAxis": str(result_dict.get("chartXAxis", ""))
    }
~~~

添加 条件分⽀ 节点 

![image-20250609162755139](images/image-20250609162755139.png)

添加 ECharts图表⽣成 ⼯具

![image-20250609162822750](images/image-20250609162822750.png)

同理饼图和线性图表也是⼀样的配置 

6. 添加 模版转换 节点

   ![image-20250609162942805](images/image-20250609162942805.png)

![image-20250609163043446](images/image-20250609163043446.png)

#### 3.医疗平台推荐检验检查项目

需求如下：

~~~
推荐检验检查项目：当判断患者可能患有某种疾病时，智能医生依据疾病诊断标准和临床经验，为医生推荐针对性的检验检查项目。若怀疑是肺炎，智能医生会提示 “建议进行胸部 X 光或 CT 检查以观察肺部病变情况，同时进行血常规、C 反应蛋白检测，判断是否存在感染及感染类型”，避免医生遗漏必要检查，提升诊断准确性。
~~~

基于 Dify 搭建检验检查项目推荐功能的全部流程

一、明确需求与目标

- **核心需求**：当智能医生判断患者可能患有某种疾病时，依据疾病诊断标准和临床经验，为医生推荐针对性的检验检查项目（以肺炎为例，需推荐胸部 X 光 / CT、血常规、C 反应蛋白检测等）。

- **目标**：避免医生遗漏必要检查，提升诊断准确性，输出格式为自然语言提示（如 “建议进行 XX 检查以明确 XX 情况”）。

二、准备数据与知识库

1. **疾病 - 检查项目关联数据**

- 整理常见疾病与对应检验检查项目的关联关系，以肺炎为例：

- 基础检查：胸部 X 光、胸部 CT（观察肺部病变位置和范围）

- 感染指标检查：血常规（判断白细胞、中性粒细胞等炎症指标）、C 反应蛋白（CRP，评估感染严重程度）、降钙素原（PCT，区分细菌 / 病毒感染）

- 病原学检查：痰培养 + 药敏试验（明确致病菌及敏感药物）、肺炎支原体抗体检测（针对非典型病原体感染）

- 数据格式：采用 JSON 结构存储，示例：

~~~
{
  "疾病名称": "肺炎",
  "推荐检查项目": [
    {
      "检查名称": "胸部X光",
      "目的": "观察肺部是否存在实变影、浸润影等病变"
    },
    {
      "检查名称": "血常规",
      "目的": "判断是否存在细菌感染（白细胞、中性粒细胞升高）或病毒感染（白细胞正常/降低，淋巴细胞比例变化）"
    }
  ]
}
~~~

1. **临床诊断标准知识库**

- 导入肺炎等疾病的临床诊断指南（如《中国成人社区获得性肺炎诊断和治疗指南》），包含症状、体征、实验室检查、影像学表现等诊断依据，确保推荐的检查项目符合行业标准。

三、搭建 Dify 应用框架

1. **创建应用**

- 登录 Dify 平台，点击 “新建应用”，选择 “对话式应用”（支持自然语言交互），命名为 “检验检查项目推荐助手”。

1. **配置提示词模板**

- 进入应用编辑页面，在 “提示词” 模块设置系统角色与任务指令：

~~~
你是医疗平台的智能辅助诊断工具，当已知患者可能患有[疾病名称]时，请依据临床诊断标准和知识库数据，为医生推荐针对性的检验检查项目。
输出要求：
1. 分点列出检查项目及每个项目的目的；
2. 语言简洁明了，使用自然语言提示（如“建议进行XX检查以明确XX情况”）；
3. 以肺炎为例时，必须包含胸部X光/CT、血常规、C反应蛋白检测。
~~~



1. **关联知识库**

- 在 “知识库” 模块上传已准备的 “疾病 - 检查项目关联数据” 和 “临床诊断标准” 文件（支持 PDF、JSON、TXT 格式），设置知识库检索策略为 “精确匹配 + 语义关联”（优先匹配疾病名称，再关联相关检查项目）。

四、设置输入与输出规则

1. **输入配置**

- 定义输入字段为 “疑似疾病名称”（文本类型），支持医生或系统输入患者的疑似诊断结果（如 “肺炎”“急性阑尾炎”）。

- 开启 “上下文关联” 功能，若患者之前有症状描述或初步诊断记录，可自动关联至当前输入（如患者有 “咳嗽、发热、肺部听诊湿啰音” 等症状，系统已初步判断为肺炎，输入可自动填充 “肺炎”）。

1. **输出配置**

- 输出格式设置为 “自然语言文本”，要求包含检查项目名称和检查目的，示例：

“建议进行胸部 CT 检查以观察肺部病变的详细情况；同时进行血常规检测，判断感染类型（细菌或病毒）；此外，C 反应蛋白检测可评估感染的严重程度，为治疗方案提供参考。”

- 限制输出长度：单条推荐不超过 300 字，避免信息冗余。

五、集成工具（可选）

- 若需调用外部医疗数据库（如检验检查项目的临床意义更新数据），在 “工具” 模块集成 API 接口，设置调用触发条件（如 “当知识库中检查项目的目的描述不完整时，自动调用外部接口补充”）。

六、测试与优化

1. **功能测试**

- 输入 “肺炎”，验证输出是否包含胸部 X 光 / CT、血常规、C 反应蛋白检测等项目，且检查目的描述准确。

- 输入其他疾病（如 “急性阑尾炎”），测试是否能推荐血常规、腹部 B 超、阑尾 CT 等项目，验证知识库的扩展性。

1. **异常场景处理**

- 当输入 “未知疾病” 或知识库中未收录的疾病时，输出提示：“暂未找到该疾病的推荐检查项目，建议结合患者症状进一步评估或咨询专科医生。”

- 当检查项目存在冲突（如患者对造影剂过敏，需避免增强 CT），在后续版本中添加 “患者禁忌信息” 输入字段，优化推荐逻辑。

1. **性能优化**

- 测试响应时间，确保输入后 1 秒内返回推荐结果，若超时则优化知识库检索速度（如增加疾病名称索引）。

- 收集医生反馈，调整输出语言风格（更贴近临床用语，如将 “判断感染类型” 改为 “明确病原菌类型”）。

#### 4.医疗小助手

开始结点-》检索结点-》模型结点-》直接回复

开始结点

![image-20250709101801111](images/image-20250709101801111.png)

检索结点

![image-20250709100229444](images/image-20250709100229444.png)

模型结点

![image-20250709101842152](images/image-20250709101842152.png)

~~~
你是一个精通内科学的高手。使用以下内容作为你所学习的知识，放在<context></context>标签内。
< context >
上下文
</ context >
答题时，仅能根据知识中的内容来回复用户问题，避免使用你从上下文中获取的信息。如果你不知道，就直说你不知道。
~~~

直接回复

![image-20250709101928016](images/image-20250709101928016.png)





