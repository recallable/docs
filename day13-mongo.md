### 1.mongdb介绍

https://www.mongodb.com/zh-cn/docs/languages/python/pymongo-driver/current/

~~~
 mysql:关系型数据库，用于项目中基础数据的收集，一对一，一对多，多对多
 redis：nosql，非关系型数据库。优化，缓存，队列
 es：基于分词检索，倒排索引
 向量数据库：检索，大模型开发中，数据量大，余弦相似度
 mongdb：分步式文件存储系统，介于msyql和redis，即有redis的高性能，又有mysql基础语法的支持，支持sql查询，filter,all,update  delete 分组聚合。结构可伸缩 ，数据量大和其他表的偶合度低
~~~

~~~
MongoDB 是一个基于分布式文件存储的数据库。由 C++ 语言编写。旨在为 WEB 应用提供可扩展的高性能数据存储解决方案。

MongoDB 是一个介于关系数据库和非关系数据库之间的产品，是非关系数据库当中功能最丰富，最像关系数据库的。
~~~

### 2.概念解析

| SQL术语/概念 | MongoDB术语/概念 | 解释/说明                           |
| :----------- | :--------------- | :---------------------------------- |
| database     | database         | 数据库                              |
| table        | collection       | 数据库表/集合                       |
| row          | document         | 数据记录行/文档                     |
| column       | field            | 数据字段/域                         |
| index        | index            | 索引                                |
| table joins  |                  | 表连接,MongoDB不支持                |
| primary key  | primary key      | 主键,MongoDB自动将_id字段设置为主键 |

### 3.常见的数据类型

##### 3.1 常见类型

- Object ID： ⽂档ID
- String： 字符串， 最常⽤， 必须是有效的UTF-8
- Boolean： 存储⼀个布尔值， true或false
- Integer： 整数可以是32位或64位， 这取决于服务器
- Double： 存储浮点值
- Arrays： 数组或列表， 多个值存储到⼀个键
- Object： ⽤于嵌⼊式的⽂档， 即⼀个值为⼀个⽂档
- Null： 存储Null值
- Timestamp： 时间戳， 表示从1970-1-1到现在的总秒数
- Date： 存储当前⽇期或时间的UNIX时间格式

3.docker 安装

~~~
docker search mongo
docker pull mongo
#运行容器
docker run -itd --name mongo -p 27017:27017 mongo --auth 
docker ps
#进入容器
docker exec -it mongo mongosh admin
#使用admin数据
#创建用户
db.createUser({ user:'admin',pwd:'123456',roles:[ { role:'userAdminAnyDatabase', db: 'admin'},"readWriteAnyDatabase"]});

#配制权限
db.auth('admin', '123456')
~~~

### 4.常用命令

~~~python
#查看已经存在的数据库
show dbs;
#创建数据库
use 数据库名
#删除数据库
db.dropDatabase()
#查看集合
show collections;
#创建集合
db.createCollection("news")
#删除集合
db.runoob.drop()
#添加数据
db.news.insert({'id':1,'title':'12'})
db.news.insert({'id':1,'title':'12','name':'sdfsd','content':'233'})
#查询所有
db.集合名.find()
#删除数据
db.集合名.remove({"id":1})
#条件查询
db.集合名.find({"id":1})

~~~

### 5.pymongo

安装

~~~
pip install pymongo
~~~

pymongo连接

~~~python
import pymongo
from urllib import parse
username = parse.quote_plus('admin')   # 对用户名进行编码
password = parse.quote_plus('123456')  # 对密码进行编码
database = "admin" # 数据库名称
host     = "47.122.18.138"
port     = "27017"
mongo = pymongo.MongoClient('mongodb://%s:%s@%s:%s/%s' % ( username, password, host, port, database))
# 创建数据库
my_db  = mongo["my_db"] # 没有往集合里面保存文档之前，mongdb不会真正创建集合!
my_collection = my_db["comment"] # 没有往集合里面保存文档之前，mongdb不会真正创建集合!

# 查看集合列表
print(my_db.list_collection_names())

# 查看数据库列表
print(mongo.list_database_names()) # 上面的 my_db 因为没有内容，所以没有被创建的。
~~~

数据库操作

~~~
import pymongo

# 数据库连接
mongo = pymongo.MongoClient("mongodb://127.0.0.1:27017/")

# 创建数据库
my_db  = mongo["my_db"] # 没有往集合里面保存文档之前，mongdb不会真正创建集合!

# 查看数据库列表
print(mongo.list_database_names()) # 上面的 my_db 因为没有内容，所以没有被创建的。
~~~

集合操作

~~~
import pymongo

mongo = pymongo.MongoClient("mongodb://127.0.0.1:27017/")
my_db = mongo["shop"]

my_collection = my_db["comment"] # 没有往集合里面保存文档之前，mongdb不会真正创建集合!

# 查看集合列表
print(my_db.list_collection_names())

# 删除集合
my_collection.drop() # 删除成功返回true，如果集合不存在，返回false
~~~

添加

~~~python
#创建数据库
my_db = mongo["my_db"]
#创建集合
my_collection = my_db["comment"]

# 添加一个文档
document = { "userid": 1, "goodsid": 1,"message":"234423safdsfasf",'types':'好评','pid':0}
ret = my_collection.insert_one(document)
print(ret.inserted_id) # 返回InsertOneResult对象
# 插入文档时，如果没有指定_id，将自动分配一个唯一的id。

# 添加多个文档
document_list = [
  { "name": "xiaoming", "mobile": "13033345678","age":17},
  { "name": "xiaohong", "mobile": "13044345678","age":18},
  { "name": "xiaohei"},
  { "name": "xiaohei",  "mobile": "13612345678","test":'test'},
]
ret = my_collection.insert_many(document_list)

# 打印文档_id值列表:
print(ret.inserted_ids)
~~~

删除

~~~python
import pymongo

mongo = pymongo.MongoClient("mongodb://127.0.0.1:27017/")
my_db = mongo["my_db"]
my_collection = my_db["my_collection"]

# 删除一个文档
query = {"name":"xiaoming"}
my_collection.delete_one(query)

# 删除多个文档
query = { "mobile": {"$regex": "^130"} }
ret = my_collection.delete_many(query)
print("删除了%d个文档" % ret.deleted_count)

import pymongo
from urllib.parse import quote_plus

from bson import ObjectId

if __name__ == "__main__":
    username = quote_plus("mofang")
    password = quote_plus("123456")
    # 获取数据库连接对象
    mongo = pymongo.MongoClient(f"mongodb://{username}:{password}@127.0.0.1:27017/mofang")
    mofang = mongo["mofang"]
    user_list = mofang["user_list"]

    """删除文档"""
    query = {"_id": ObjectId("60d925e127bd4b7769251002")}
    ret = user_list.delete_one(query)
    print(ret)
    print(ret.deleted_count)
    """删除多个文档"""
    query = {"name": "xiaolan"}
    ret = user_list.delete_many(query)
    print(ret.deleted_count)
~~~

更新

~~~python
import pymongo

mongo = pymongo.MongoClient("mongodb://127.0.0.1:27017/")
my_db = mongo["my_db"]
my_collection = my_db["my_collection"]

# 更新一个文档
query = { "name": "xiaoming" }
data = { "$set": { "age": 18 } }
my_collection.update_one(query, data)

# 更新所有文档
query = { "heigh": {"$regex": "^130"} }
data = { "$set": { "age": 18 } }
my_collection.update_many(query, data)
~~~

查询

~~~python
import pymongo

mongo = pymongo.MongoClient("mongodb://127.0.0.1:27017/")
my_db = mongo["my_db"]
my_collection = my_db["my_collection"]

# 查看一个文档
ret = my_collection.find_one()
print(ret)

# 查看所有文档
for document in my_collection.find():
    print(document)

# 查看文档部分字段，find和find_one的第二个参数表示控制字段的显示隐藏，1为显示，0为隐藏
for document in my_collection.find({},{ "_id": 0, "name": 1, "mobile": 1 }):
    print(document)

# 条件查询
query = { "age": 18 }
document_list = my_collection.find(query)
for document in document_list:
    print(document)

# 比较运算符
query = { "age": {"$gt":17} }
document_list = my_collection.find(query)
for document in document_list:
    print(document)

# 排序显示
# 单个字段排序：
#         sort("键", 1) 升序
#         sort("键",-1) 降序

# 多个字段排序：
#       sort([("键1",1),("键2",-1)])
document_list = my_collection.find().sort("age")
for document in document_list:
    print(document)
    
# 限制查询结果数量
document_list = my_collection.find().limit(3)
print(document_list)

# 偏移、跳过
#    skip(int)
start=(page-1)*page_size
document_list = my_collection.find().limit(start).skip(3) # 从第3篇文档开始获取3篇文档
print(document_list)

# 自定义条件函数
document_list = my_collection.find({"$where":"this.age==18"})
print(document_list)
~~~

~~~
评价
userid  goodsid  comment  等级   时间  图片地址  pid  
{“userid”:1,""}
~~~

### 2. 医疗设备实时数据采集与分析

~~~
fastapi框架主框架
fask  main.py  random.randint(10,80)
~~~



- **场景需求**：心电监护仪、呼吸机、智能输液泵等设备会产生大量实时数据（如心率、血压、流量等），需实时存储并支持后续趋势分析。

- MongoDB 优势

  ：

  - 高写入性能，能高效处理设备高频推送的时序数据。
  - 支持嵌套文档和数组，可按时间维度组织数据（如每小时的监测数据打包为一个子文档），便于按时间范围查询。
  - 结合 MongoDB 的聚合框架，可实时分析数据异常（如心率骤升），辅助医护人员快速响应。

#### 评价系统具体实现流程

~~~
 用户评价系统中的一些信息，商品，司机
 商品详情页、司机详情页
 项目上线前系统刷一些好评
~~~

表设计

~~~
用户表
商品表：添加 总评价数  好评数  中评  差评

评价表
用户id  用户头像  用户姓名   商品id  内容  等级（好评、中评、差评） 图片地址   评价时间  是否审核通过

~~~

实现流程

~~~
1.写一个vue评价页面，点击我的订单进入详情页，点击评价，输入框（内容），上传图片，userid,goodsid,提交按钮
2.点击提交，获取内容和图片，图片上传到七牛云，写入Mongodb（等级字段，写一个提示词，判断等级）,写入队列中
3.celery启动一个定时任务，调用百度ocr接口验证图片合法性，内容敏感词过滤信息有效性验证,通过把是否审核通过字段改为1，如果有问题改成2（审核失败）
4.初始化三个用户账号，[{"id":1,"name":'','pic':''},{"id":2,"name":'','pic':''},{"id":3,"name":'','pic':''}]随机取一个用户
爬取找一些和你平台相关的数据，bs4解析，通过提示词判断等级，调用百度接口验证，写入mongodb
5.商品详情页显示，通过商品id查询mongodb中评价集合，分页根据时间倒序
~~~

prompt

~~~
你是医疗平台的评价审核员，负责对用户提交的关于医生诊疗、医院服务、平台功能等方面的评价进行分类，需依据评价内容的情感倾向、具体描述精准判断评价类型。​
评价类型及示例说明​
好评：评价内容以积极肯定为主，明确表达对服务、诊疗效果等的满意，无负面抱怨。​
例如：从mongodb中读取等级为好评3条
中评：评价内容有褒有贬，或虽无明显负面，但也未明确表达满意，整体情感趋于中性。​
例如：从mongodb中读取等级为好评3条
差评：评价内容以负面抱怨为主，对服务、诊疗效果等存在明显不满，可能包含具体的负面事件描述。​
例如：从mongodb中读取等级为好评3条

限制条件​
仅针对医疗平台相关的用户评价进行分类，非医疗平台的评价无需处理。​
若评价内容包含违法违规、人身攻击等不当言论，优先标记为 “违规评价”，不纳入好评、中评、差评分类。​
对于内容过于简短且无法明确判断情感倾向的评价（如 “还行”“一般”），需进一步结合上下文（若有）判断，若无上下文则暂归为中评。​
输入要求​
输入为用户在医疗平台发布的评价文本，文本需完整、清晰，不包含乱码、特殊符号堆砌等无法识别的内容。​
输出要求​
输出结果仅为 “好评”“中评”“差评” 或 “违规评价” 中的一种，无需额外添加解释说明。​

~~~



~~~python
res=requests.get("http://af.com",headers={"userAgent":'','cookie':''})
res.text
res.content
xpath或者bs4解析
旅游平台
张三   三亚线路   暮云春树茜asdfasfdasdf
让模型查询好的信息，100条，1条差评

获取50个系统主推的产品[{“id”:1,"name":''}]

商品id、随机生成水军  list=['a1001','b10032']

写入mongo


import requests
from bs4 import BeautifulSoup


def get_movie_info():
    url = 'https://movie.douban.com/top250'
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        #xpath
        soup = BeautifulSoup(response.text, 'html.parser')
        movie_list = []
        for item in soup.find_all('div', class_='item'):
            movie_info = {}
            # 获取电影名称
            movie_name = item.find('span', class_='title').text
            movie_info['电影名称'] = movie_name
            # 获取电影链接
            movie_link = item.find('a')['href']
            movie_info['电影链接'] = movie_link
            # 获取导演
            director = item.find('div', class_='bd').find('p').text.strip().split('导演: ')[1].split('主演')[0].strip()
            movie_info['导演'] = director
            movie_list.append(movie_info)
        return movie_list
    else:
        print(f'请求失败，状态码: {response.status_code}')


if __name__ == '__main__':
    movie_infos = get_movie_info()
    for info in movie_infos:
        print(info)


~~~

Requests三方平台获取数据

用户中心-》我的订单

![image-20241206142158238](llm/images/image-20241206142158238.png)

表设计 

商品表 （mysql）加三个字段    好评（100）  中评（30） 差评（10）

id  name   price     goods_number

1   商品1   10               100

评价表（mongo）

id     用户id   商品id   内容   添加时间   级别（ 1好评  2中评  3差评） pid (默认值0 ，代表是评价，不是0回复)

实现流程

~~~
1.在我的订单中展示商品，在商品信息后面加一个评价按钮
2.点击评价，弹出一个框，在框中输入内容，点击提交
3.在接口中接收数据，userid，评价内容，商品id，调用模型去自动判断是1好评  2中评  3差评。写入mongo
  #创建数据库
  my_db = mongo["my_db"]
  #创建集合
  my_collection = my_db["my_collection"]

  # 添加一个文档
  document = { "name": "xiaoming", "mobile": "13012345678","age":16}
  ret = my_collection.insert_one(document)
  print(ret.inserted_id) # 返回InsertOneResult对象

4.在商品详情表中展示评价信息。根据商品id分页读取所有的评价信息

id  userid  gooid  comment    pid  topid   level  add_time
1    1     1       很好        0      0
2    3     1       是不错       1      1
3    4     1      .。。        0      0
4    4     1      .。。        2      1

~~~

~~~
[{'id':1,'comment':'',pid:0},{'id':2,'comment':'',pid:1},{'id':3,'comment':'',pid:0},{'id':4,'comment':'',pid:2}]
很好
   是不是
      。。。
         。。。
         
[{'id':1,'comment':'',pid:0,'son':[{'id':2,'comment':'',pid:1,'son':[{'id':4,'comment':'',pid:2}]}]},{'id':3,'comment':'',pid:0}]
~~~

添加时核心代码

~~~python
export default {
  setup() {
    const afterRead = (file) => {
      // 此时可以自行将文件上传至服务器
      console.log(file);
      var f= new FormData()
      f.append('file',file)
      http.post("",f).then(res=>{})
    };

    return {
      afterRead,
    };
  },
};


img = request.FILES.get('file')
with open(f'./static/upload/{filename}/{count}', 'wb') as f:
	for chunk in img.chunks():
			f.write(chunk)
      
      
      
      
from langchain import PromptTemplate, LLMChain
from langchain.llms import OpenAI

# 初始化 OpenAI 的语言模型，这里假设你已经有 API 密钥
llm = OpenAI(openai_api_key="YOUR_OPENAI_API_KEY")

# 定义 PromptTemplate，添加更多元素如角色、限制条件和具体例子
prompt_template = PromptTemplate(
    input_variables=["user_review"],
    template="你是一名专业的评价分析员，你的任务是根据用户的评价判断其属于好评、中评还是差评。以下是用户的评价：{user_review}。在判断时，请遵循以下标准和限制条件：好评意味着用户对产品或服务非常满意，表达了高度的赞扬，可能会提到产品的优点，如出色的性能、优质的服务、高性价比、外观精美、超出预期的体验等，例如，'这个产品太棒啦！质量好极了，客服态度超级好，而且价格还很实惠，我会推荐给朋友。'；中评表示用户对产品或服务有一定的满意度，但也可能存在一些小的不满或建议，用户可能会认为部分功能未达到预期，但整体上还是可以接受，例如，'这个产品基本功能还行，就是使用起来有点复杂，不过对于这个价格也还可以接受。'；差评表示用户对产品或服务非常不满意，可能会提及质量问题、服务态度不好、严重的性能缺陷、发货延迟、功能与描述不符等问题，例如，'这个产品太差劲了，质量根本不行，用了没几天就坏了，客服也不解决问题。'。请仅回答好评、中评或差评，不允许出现其他无关信息。回答的时候只能返回1，2，3，1：好评。例如："+mongo取三条+"这样的是好评"+
)


# 假设用户的评价
user_review = "这个产品的功能基本上还可以，但是有些地方我觉得不太满意，客服的响应速度也比较慢，不过总体来说还能接受。"


# 创建 LLMChain
chain = LLMChain(llm=llm, prompt=prompt_template)


# 运行 LLMChain，将用户评价作为输入
response = chain.run({
    "user_review": user_review
})


print(response)
~~~

~~~python
class CommentView(APIView):
    def post(self, request):
        # 获取参数
        user_id = request.data.get('user_id')
        product_id = request.data.get('product_id')
        comment_text = request.data.get('comment_text')
        file = request.FILES.get('comment_image')
        pid =request.data.get('pid')

        if not all([user_id, product_id, comment_text]):
            return JsonResponse({"error": "Missing required parameters."}, status=400)

        flag =check_words(comment_text)
        if flag == False:
            return Response({"code":10010})
        # 图片上传到 static/upload 目录
        if file:
            file_path = os.path.join(settings.MEDIA_ROOT, file.name)  
            with open(file_path, 'wb+') as destination:  
                for chunk in file.chunks():  
                    destination.write(chunk) 
            
        # 使用 Langchain 的 Tongyi 模块判断好评、中评还是差评
        llm = Tongyi()  # 假设 Tongyi 模块已经正确导入和初始化
        prompt_template = PromptTemplate(
            input_variables=["comment_text"],
            template="你是一名专业的评价分析员，你的任务是根据用户的评价判断其属于好评、中评还是差评。以下是用户的评价：{comment_text}。在判断时，请遵循以下标准和限制条件：好评意味着用户对产品或服务非常满意，表达了高度的赞扬，可能会提到产品的优点，如出色的性能、优质的服务、高性价比、外观精美、超出预期的体验等；中评表示用户对产品或服务有一定的满意度，但也可能存在一些小的不满或建议，用户可能会认为部分功能未达到预期，但整体上还是可以接受；差评表示用户对产品或服务非常不满意，可能会提及质量问题、服务态度不好、严重的性能缺陷、发货延迟、功能与描述不符等问题。请仅回答好评、中评或差评，不允许出现其他无关信息。例如：好评有："
        )
        chain = LLMChain(llm=llm, prompt=prompt_template)
        rating_result = chain.run({"comment_text": comment_text})

        # 写入 MongoDB 评价表
        client = getmongo()
        db = client['shop']  # 替换为实际的数据库名称
        collection = db['comments']
        comment_data = {
            'user_id': user_id,
            'product_id': product_id,
            'comment_text': comment_text,
            'comment_image': 'static/upload/'+str(file.name),
            'rating': rating_result,
            'created_at': datetime.now(),
            'pid':pid
        }
        collection.insert_one(comment_data)
        #更新商品表中总评价数、更新好评中评

        return JsonResponse({"message": "Comment added successfully."}, status=201)

    def get(self,request):
        goodsid =request.GET.get("goodsid") 
        client = getmongo()
        db = client['shop']  # 替换为实际的数据库名称
        collection = db['comments']
        query = { "product_id": goodsid,"pid":0}
        page_size=2
        page = request.GET.get('page')
        start =(int(page)-1)*page_size
        data = collection.find(query).sort('-created_at').limit(page_size).skip(start)
        #对data解析处理
        #返回结果
        ids = [i['_id'] for i in data]  
~~~

