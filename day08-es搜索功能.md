### 1、首页搜索功能

<img src="images/a.png">

~~~
 select id,title from  where title like '%%' union all select id,name as title from ..
~~~

#### 一、功能概述

丁香医生的搜索功能允许用户对文章、疾病、医生、药品、医院相关信息进行查找，旨在为用户快速精准地提供健康医疗领域的各类资讯和服务资源。

#### 二、用户需求

1. **信息获取**：用户希望通过输入关键词，快速获取准确且全面的健康科普文章、疾病介绍及治疗手段、医生的专业信息及出诊安排、药品的功效及使用说明、医院的科室及就医流程等内容。
2. **操作便捷**：简洁直观的搜索界面，方便输入和触发搜索；支持模糊搜索，降低输入要求，提升搜索效率。
3. **结果呈现**：搜索结果分类清晰展示，重要信息突出显示，提供筛选和排序功能，帮助用户快速定位所需内容。

#### 三、功能需求

1. **搜索输入**：提供文本输入框，允许输入中文、英文、数字等字符；支持语音输入，方便特殊场景下的操作。
2. **搜索匹配**：具备模糊匹配能力，纠正拼写错误；支持同义词、近义词搜索，扩大搜索范围。
3. **搜索范围**：可按文章、疾病等类别精准搜索，也可进行全局搜索。
4. **结果展示**：以列表形式呈现结果，显示标题、摘要、来源等关键信息；不同类别采用不同标识区分；提供分页或无限滚动浏览方式。
5. **筛选排序**：可根据发布时间、相关度等条件排序；能按信息类型、发布者等条件筛选。

#### 四、非功能需求

1. **性能**：快速响应搜索请求，控制加载时间；处理大量数据和高并发访问。
2. **准确性**：保证搜索结果的质量和相关性，定期更新维护数据。
3. **兼容性**：在网页端、移动端等不同设备和主流浏览器上正常运行。
4. **安全性**：保护用户隐私，对搜索数据加密处理。

### 2、技术栈选择

#### 1、mysql模糊查询

假设要一次性查找所有包含 “感冒” 相关的信息，可以使用`UNION`操作符将多个表的查询结果合并：

```sql
(SELECT title AS result, '文章' AS type FROM articles WHERE title LIKE '%感冒%')
UNION
(SELECT disease_name AS result, '疾病' AS type FROM diseases WHERE disease_name LIKE '%感冒%')
UNION
(SELECT doctor_name AS result, '医生' AS type FROM doctors WHERE doctor_name LIKE '%感冒%')
UNION
(SELECT medicine_name AS result, '药品' AS type FROM medicines WHERE medicine_name LIKE '%感冒%')
UNION
(SELECT hospital_name AS result, '医院' AS type FROM hospitals WHERE hospital_name LIKE '%感冒%');
```

存在的问题

- **缺乏索引优化**：示例代码中没有为用于模糊查询的字段建立索引。在实际应用中，文章、疾病、医生等表的数据量可能非常大，对于频繁进行模糊查询的字段，如`articles.title`、`diseases.disease_name` 等，没有索引会导致每次查询都进行全表扫描，查询性能较低。例如，在`articles`表数据量达到百万级时，执行`SELECT * FROM articles WHERE title LIKE '%感冒%';`这样的查询可能会花费很长时间。
- **联合查询性能损耗**：使用`UNION`进行多表联合模糊查询时，会对每个子查询的结果进行合并操作，这在数据量较大时会消耗较多的系统资源和时间。并且，`UNION`操作默认会去除重复的结果，如果不希望去重而使用`UNION ALL`，又需要额外处理可能出现的重复数据问题 

#### 2、es优化

Elasticsearch 是一款开源的分布式、高可扩展、高性能的搜索和数据分析引擎，在现代数据处理和信息检索领域应用广泛。

- **分布式与高可用性**：Elasticsearch 采用分布式架构，数据会被自动分片并分布在多个节点上，同时每个分片可以有多个副本。这使得集群能够自动进行负载均衡，当部分节点出现故障时，数据和请求可以自动转移到其他健康的节点上，保证系统的高可用性和数据的安全性。
- **强大的搜索功能**：支持多种类型的搜索，包括全文搜索、精确匹配搜索、范围搜索、模糊搜索等。它使用倒排索引结构，能够快速地对大量文本数据进行索引和搜索，实现高效的信息检索。
- **实时性**：数据一旦被索引，就可以立即被搜索到，具有近乎实时的搜索能力。这使得它非常适合用于对数据及时性要求较高的场景，如实时日志分析、实时监控等。
- **可扩展性**：可以轻松地扩展集群规模，通过添加更多的节点来处理不断增长的数据量和查询请求。无论是小型的单节点应用，还是大型的分布式集群，Elasticsearch 都能灵活适应。
- **数据分析能力**：除了搜索功能外，还具备强大的数据分析能力。通过聚合操作，可以对数据进行分组、统计、计算平均值、最大值、最小值等，方便用户从大量数据中提取有价值的信息和洞察。

数据模型

- **索引（Index）**：类似于数据库中的数据库，是一个逻辑上的存储单元，包含了一组具有相似结构的文档。
- **类型（Type）**：在索引中，可以定义不同的类型，用于区分不同结构的文档。不过在 Elasticsearch 7.0 及以后的版本中，逐渐弱化了类型的概念，推荐每个索引只使用一种类型。
- **文档（Document）**：是 Elasticsearch 中最小的数据单元，类似于数据库中的一行记录，以 JSON 格式进行存储，包含了各个字段及其对应的值。
- **字段（Field）**：文档中的一个属性，类似于数据库中的列，每个字段都有自己的数据类型，如字符串、数字、日期等。

工作原理

- **索引过程**：当数据被写入 Elasticsearch 时，首先会对文档进行分析，将文本内容拆分成一个个单词（术语），并建立倒排索引。倒排索引记录了每个单词在哪些文档中出现过，以及出现的位置等信息，这样在搜索时就可以快速定位到包含特定单词的文档。
- **搜索过程**：用户发送搜索请求后，Elasticsearch 会根据搜索条件在倒排索引中查找相关的文档，然后对结果进行评分和排序，最后将最相关的文档返回给用户。搜索过程涉及到多个组件的协作，包括查询解析器、索引搜索器、结果合并器等。

应用场景

- **网站搜索**：为网站提供强大的搜索功能，帮助用户快速找到所需的内容，如商品搜索、文章搜索等。
- **日志分析**：收集和分析大量的日志数据，用于监控系统运行状态、排查故障、发现异常行为等。例如，分析服务器日志、应用程序日志等，以便及时发现问题并采取相应的措施。
- **数据分析**：对各种业务数据进行分析，支持实时的数据分析和可视化。可以帮助企业快速了解业务趋势、用户行为等，为决策提供数据支持。
- **安全监控**：用于监控网络安全事件、检测潜在的威胁和攻击行为。通过对大量的安全日志和事件数据进行分析，及时发现异常活动并发出警报。
- **企业级应用**：在企业内部的各种应用中，如知识管理系统、客户关系管理系统等，提供搜索和数据分析功能，提高企业的工作效率和决策能力。

#### 3、倒排索引介绍



<img src="images/es.png">

~~~
news
1    我是小学生,学生
2    学生喜欢学习
3    学生都不好受

我是小学生   我   是  小 学生
学生喜欢学习  学生  喜欢  学习
学生-》[{1,3,2},{2,0,1}]
~~~

倒排索引的结构
根据倒排索引的概念，我们可以用一个 Map来简单描述这个结构。这个 Map 的 Key 的即是分词后的单词，这里的单词称为 Term，这一系列的 Term 组成了倒排索引的第一个部分 —— Term Dictionary (索引表，可简称为 Dictionary)。

倒排索引的另一部分为 Postings List（记录表），也对应上述 Map 结构的 Value 部分集合。

记录表由所有的 Term 对应的数据（Postings） 组成，它不仅仅为文档 id 信息，可能包含以下信息：

文档 id（DocId, Document Id），包含单词的所有文档唯一 id，用于去正排索引中查询原始数据。
词频（TF，Term Frequency），记录 Term 在每篇文档中出现的次数，用于后续相关性算分。
位置（Position），记录 Term 在每篇文档中的分词位置（多个），用于做词语搜索（Phrase Query）。
偏移（Offset），记录 Term 在每篇文档的开始和结束位置，用于高亮显示等。
<img src="images/es2.png">

### 3、elasticsearch中支持的常见字段数据类型：

| 类型        | 描述                                                         |
| ----------- | ------------------------------------------------------------ |
| **text**    | 字符串类型，可以模糊查询, 可以分词查询，不能聚合、排序       |
| **keyword** | 字符串类型，只能精准查询, 不能分词查询，可以聚合、排序       |
| **long**    | 有符号的64位整数, 范围:[−2<sup>63</sup> ~ 2<sup>63</sup>-1]  |
| **Integer** | 有符号的32位整数, 范围: [−2<sup>31</sup> ~ 2<sup>31</sup>-1] |
| short       | 有符号的16位整数, 范围: [-32768 ~ 32767]                     |
| byte        | 有符号的8位整数, 范围: [-128 ~ 127]                          |
| **float**   | 32位单精度浮点数                                             |
| double      | 64位双精度浮点数                                             |
| **boolean** | 布尔类型，支持使用字符串，数字等零值表示true/false           |
| **date**    | 日期类型，                                                   |
| date_nanos  | 日期纳秒类型，                                               |
| binary      | 二进制类型，Base64编码字符串的二进制值                       |
| **Range**   | 范围类型，有integer_range`, `float_range`, `long_range`, `double_range`, `date_range等 |
| **array**   | 数组类型，ES中没有专门的数组类型, 直接使用[ ]定义即可，所有的成员的值必须是同一种数据类型 |
| **object**  | 对象类型，以json对象为结构                                   |

### 4、es 文档操作

| 请求方法/method  | uri地址                         | 描述                                                      |
| ---------------- | ------------------------------- | --------------------------------------------------------- |
| PUT（创建,修改） | `/索引名称/_doc/文档id`         | 创建文档（指定文档id）                                    |
| POST（创建）     | `/索引名称/_doc/文档id`         | 创建文档，如果uri地址只是以_doc结尾，文档id是随机生成的） |
| POST（修改）     | `/索引名称/_doc/文档id/_update` | 修改文档                                                  |
| DELETE（删除）   | `/索引名称/_doc/文档id`         | 删除文档                                                  |
| GET（查询）      | `/索引名称/_doc/文档id`         | 查询文档通过文档ID                                        |
| POST（查询）     | `/索引名称/_doc/文档id/_search` | 查询所有数据                                              |

### 5、es部署

docker

~~~
linux两个版本,centos7  ubuto
虚拟机： windows centos7，

仓库、镜像、容器
从中央仓库拉取镜像，通过镜像可以创建容器
~~~

docker安装

~~~
#升级所有包同时也升级软件和系统内核；
yum -y update 
#只升级所有包，不升级软件和系统内核
yum -y upgrade

#删除自带的docker
yum remove docker  docker-common docker-selinux docker-engine

1.安装需要的软件包， yum-util 提供yum-config-manager功能，另两个是devicemapper驱动依赖
yum install -y yum-utils device-mapper-persistent-data lvm2

设置一个yum源，下面两个都可用,选择一个
yum-config-manager --add-repo http://download.docker.com/linux/centos/docker-ce.repo（中央仓库）
 
yum-config-manager --add-repo http://mirrors.aliyun.com/docker-ce/linux/centos/docker-ce.repo（阿里仓库）

#查看可用版本
yum list docker-ce --showduplicates | sort -r
#安装docker
yum -y install docker-ce-18.03.1.ce

#设置开机启动
systemctl start docker
systemctl enable docker

xshell
~~~

docker常用命令

~~~
三部分：仓库、镜像、容器
docker images 查看镜像 
docker search 查找
docker pull 下载镜像
docker exec  -it 
docker start
       stop
       restart
       rm 
       -v

~~~

~~~

docker network create elastic
docker pull docker.elastic.co/elasticsearch/elasticsearch:7.7.0
~~~

~~~
docker run --name elasticsearch -d -e ES_JAVA_OPTS="-Xms512m -Xmx512m" -e "discovery.type=single-node" -p 9200:9200 -p 9300:9300 docker.elastic.co/elasticsearch/elasticsearch:7.7.0 
~~~

### 6、es基础语法

http://121.40.61.16:9200/shopping

创建索引  地址加索引名

~~~
发送put请求：http://124.71.227.70/:9200/shopping
~~~

查看索引

~~~
发送get请求： http://localhost:9200/shopping

查看所有索引
http://localhost:9200/_cat/indices?v
~~~

删除索引

~~~
发送delete请求  http://localhost:9200/shopping
~~~

添加数据

~~~
发送post请求 http://121.40.61.16:9200/shopping/_doc

{
	"name":"张三",
	"age":10,
	"category":1,
	"status":1,
	"online":2
}

幂等性操作  
添加时添加id  http://localhost:9200/shopping/_doc/1001
~~~

查询数据

~~~
发送get请求  http://localhost:9200/shopping/_doc/1002
查询全部  http://localhost:9200/shopping/_search
~~~

修改

~~~
完全覆盖 
发送put请求 http://localhost:9200/shopping/_doc/1001

修改某个属性
发送post请求 http://localhost:9200/shopping/_update/1001
{
	"name":"张三22"
}

~~~

删除

~~~
完全覆盖 
发送delete请求 http://localhost:9200/shopping/_doc/1001
~~~

条件查询

~~~json
get http://localhost:9200/shopping/_search

{
	"query":{
		"match":{"category":1}
	}
}

查询所有数据
{
	"query":{
		"match_all":{}
	}
}
~~~

分页查询

~~~
page=5
page_size=10

from = (page-1)*page_size
~~~



~~~
{
	"query":{
		"match_all":{}
	},
	"from":0,
	"size":2
}


指定字段
{
	"query":{
		"match_all":{}
	},
	"from":0,
	"size":2,
	"_source":["name","age"]
}
~~~

排序

~~~
{
	"query":{
		"match_all":{}
	},
	"from":0,
	"size":2,
	"_source":["name","age"],
	"sort":{
		"age":{
			"order":"asc"
		}
	}
}
~~~

多条件查询

And

~~~
{
	"query":{
		"bool":{
			"must":[
				{"match":{"age":10}},
				{"match":{"name":"张三"}},
				{"match":{"age":10}}
				]
		}
	},
	"from":0,
	"size":2,
	"_source":["name","age"],
	"sort":{
		"age":{
			"order":"desc"
		}
	}
}

select * from users where age=10 and name="张三"
~~~

or

~~~
{
	"query":{
		"bool":{
			"should":[
				{"match":{"age":10}},
				{"match":{"name":"张三"}}
				]
		}
	},
	"from":0,
	"size":2,
	"_source":["name","age"],
	"sort":{
		"age":{
			"order":"desc"
		}
	}
}

select * from users where age=10 or name="张三"
~~~

范围查询

~~~
{
	"query":{
		"bool":{
			"should":[
				{"match":{"age":10}},
				{"match":{"name":"张三"}}
			],
			"filter":{
				"range":{
					"age":{"gt":3}
				}
			}
		}
	},
	"from":0,
	"size":2,
	"_source":["name","age"],
	"sort":{
		"age":{
			"order":"desc"
		}
	}
}

~~~



### 7、项目中的使用

#### 1.数据的导入，把mysql数据导入es

pip3 install elasticsearch==7.7.0

~~~python
1.在首页、其他页面加搜索功能
2.点击提交，请求接口，携带参数是“搜索内容”
3.接口

from elasticsearch import Elasticsearch
es = Elasticsearch("http://121.40.61.16:9200/")

class SearchData(ApiView):
   def post(self,request):
      #数据同步
      news = News.objects.all()
      for i in news:
        es.index(index='doctor', body={
                'id': i.id,
                'table_name': 'doctor',
                'name': i.name,
                'type':'news'
            })
          
     
   def get(self,request):
       title = request.GET.get('title')
       dsl={
        "query":{
          "match":{"name":title}
        }
      }
      res = es.search(index="doctor", body=dsl)
      print(res['hits']['hits'])
       
~~~



~~~python
from elasticsearch import Elasticsearch
es = Elasticsearch("http://121.40.61.16:9200/")
es.index(index='doctor', body={
                'id': 1,
                'table_name': 'doctor',
                'name': "小明",
                'type':'doctors'
            })

dsl={
	"query":{
		"match_all":{}
	}
}
res = es.search(index="doctor", body=dsl)
print(res['hits']['hits'])
~~~

数据同步，上线前把mysql中三个表中的数据同步到es

~~~python

doctor=Doctor.objects.all()
for i in doctor:
		es.index(index='doctor', body={
                'id': i.id,
                'table_name': 'doctor',
                'name': i.name,
                'type':'doctors'
            })

news=News.objects.all()
for i in news:
		es.index(index='doctor', body={
                'id': i.id,
                'table_name': 'doctor',
                'name': i.title,
                'type':'news'
            })

~~~

创建分片和索引

~~~python
from elasticsearch import Elasticsearch
from elasticsearch.exceptions import RequestError

# 初始化ES客户端（根据你的ES地址配置）
es = Elasticsearch(["http://localhost:9200"])  # 替换为你的ES集群地址

# 索引名称
index_name = "doctor"

# 检查索引是否已存在，不存在则创建
if not es.indices.exists(index=index_name):
    try:
        # 创建索引，指定3主分片、2副本
        es.indices.create(
            index=index_name,
            body={
                "settings": {
                    "number_of_shards": 3,  # 3个主分片（创建后不可修改）
                    "number_of_replicas": 1  # 每个主分片对应2个副本（可后续修改）
                },
                # 可选：定义映射（如果需要指定字段类型等）
                "mappings": {
                    "properties": {
                        "id": {"type": "integer"},
                        "table_name": {"type": "keyword"},
                        "name": {"type": "text"},
                        "type": {"type": "keyword"}
                    }
                }
            }
        )
        print(f"索引 {index_name} 创建成功，3主分片+2副本")
    except RequestError as e:
        print(f"创建索引失败：{e}")


# 步骤2：索引数据（你的原有逻辑，基于已创建的索引）
news = News.objects.all()  # 假设News是Django模型
for i in news:
    es.index(
        index=index_name,
        body={
            'id': i.id,
            'table_name': 'doctor',  # 这里注意：table_name是'doctor'，和索引名一致？
            'name': i.title,
            'type': 'news'
        }
    )
print("数据索引完成")
~~~

数据同步问题

~~~
搜索
医生、文章、医院：时时更新
~~~

定时同步

~~~
读取mysql中所有数据写入es,把最大的id存入redis中,新增
修改删除，把数据修改es
celery启动一个定时任务，每小时执行一次，读取mysql binlog日志查询条件大于redis中存储的id
~~~

时时同步

```bash
pip3 install mysql-replication
```

~~~python
from pymysqlreplication import BinLogStreamReader
from pymysqlreplication.row_event import (
    WriteRowsEvent,
    DeleteRowsEvent,
    UpdateRowsEvent,
)
import re
from elasticsearch import Elasticsearch


def main():
    es = Elasticsearch(['http://localhost:9200'])  # 连接到 Elasticsearch 服务器，根据实际情况修改地址my.ini,my.cnf
    stream = BinLogStreamReader(
        connection_settings={
            "host": "localhost",  # MySQL 主机地址
            "port": 3306,  # MySQL 端口
            "user": "root",  # MySQL 用户名
            "passwd": "password",  # MySQL 密码，根据实际情况修改
        },
        only_events=[WriteRowsEvent,DeleteRowsEvent, UpdateRowsEvent],  # 只监听删除和更新事件
        server_id=100,  # 服务器 ID，根据需要修改
    )

    table_pattern = re.compile(r'(users|news)')  # 匹配 users 或 news 表的正则表达式

    try:
        for binlogevent in stream:
            if isinstance(binlogevent, DeleteRowsEvent):
                for row in binlogevent.rows:
                    table = binlogevent.table
                    if table_pattern.match(table):
                        print(f"Detected DELETE on table {table}")
                        es.index(
                            index="binlog_index",  # Elasticsearch 索引，根据需要修改
                            body={
                                "event_type": "DELETE",
                                "table": table,
                                "row": row,
                                "timestamp": binlogevent.timestamp,
                            },
                        )
            elif isinstance(binlogevent, UpdateRowsEvent):
                for row in binlogevent.rows:
                    table = binlogevent.table
                    if table_pattern.match(table):
                        print(f"Detected UPDATE on table {table}")
                        es.index(
                            index="binlog_index",  # Elasticsearch 索引，根据需要修改
                            body={
                                "event_type": "UPDATE",
                                "table": table,
                                "row": row,
                                "timestamp": binlogevent.timestamp,
                            },
                        )
               elif isinstance(binlogevent, WriteRowsEvent):
                for row in binlogevent.rows:
                    table = binlogevent.table
                    if table_pattern.match(table):
                        print(f"Detected insert on table {table}")
                        es.index(
                            index="binlog_index",  # Elasticsearch 索引，根据需要修改
                            body={
                                "event_type": "INSERT",
                                "table": table,
                                "row": row,
                                "timestamp": binlogevent.timestamp,
                            },
                        )
    except Exception as e:
        print(f"Error occurred: {e}")
    finally:
        stream.close()


if __name__ == "__main__":
    main()

~~~

### 8、搜索代码

~~~python
 class Search(APIView):
    def get(self,request):
        #获取当前页
        page = request.GET.get("page")
        #每页显示多少条
        page_size=2
        #搜索内容
        mes = request.GET.get('mes')
        #计算开始位置
        start = (page-1)*page_size
 
       dsl={
              "query":{
                  "match":{"name":mes}
              },
              "from":start,
              "size":page_size,
              "_source":["name","age"],
              "sort":{
                "age":{
                  "order":"desc"
                }
              }

          }
          res = es.search(index="doctor", body=dsl)
          print(res['hits']['hits'])
          return 'ok'
~~~

### 9、复杂业务场景查询

名称    星级    入住时间   结束时间   价格区间

课程名       讲师      价格

~~~
mysql

select *  from 表名  where   name=''
select *  from 表名  where   star=''
select *  from 表名  where   name=''  and star=''


where = 'where  1=1 '
if name:
   where = where + ' and name='+name
if star:
		where = where + ' and star='+star
		
select * from 表名  where 1=1  and name=''  and  stime=

django
q = Q()

if name:
   q = q & Q(name=name)

~~~



~~~python
from elasticsearch import Elasticsearch, helpers  
import datetime  
  
# 连接到 Elasticsearch 客户端  
es = Elasticsearch(["http://localhost:9200"])  
  
# 定义索引名称  
index_name = "your_index_name"  
  
# 定义查询函数  
def multi_condition_query(stime=None,endtime=None,name=None, gender=None):  
    list=[]
      
    # 添加时间条件（假设时间字段为 'timestamp' 且格式为 ISO 8601）  
    if stime and endtime:  
        time_range_query = {  
            "range": {  
                "timestamp": {  
                    "gte": stime,  # 开始时间  
                    "lte": endtime
                }  
            }  
        }  
       list.append(time_range_query)  
      
    # 添加姓名条件  
    if name:  
        name_query = {  
            "match": {  
                "name": name  
            }  
        }  
        list.append(name_query)  
      
    # 添加性别条件  
    if gender:  
        gender_query = {  
            "match": {  
                "gender": gender  
            }  
        }  
       list.append(gender_query)  
      
    # 如果没有 must 条件，则查询所有（可选）  
   
      
    return list  

class SearchView(APIView):
  def get(self,request):
      # 示例查询  
      stime =   request.GET.get('stime')
      endtime =   request.GET.get('endtime')
      name_condition = request.GET.get('name')  # 可选，设置姓名条件  
      gender_condition = request.GET.get('gender')  # 可选，设置性别条件  
      page = request.GET.get('page')  # 可选，设置性别条件 
      page_size=10

      query = multi_condition_query(stime, endtime, gender_condition)  

       query1 = {  
          "query": {  
            "bool": {  
              "must": [],  
              "should": []  
            }  
          },
          "from":start,
          "size":10,
          "_source":['name','age']
        } 

        if len(query)>0:
          for i in list:
             query1["query"]["bool"]["must"].append(i) 
        else:
           query1["query"]["match_all"] = {}  
           del query1["query"]["bool"]  



      # 打印查询语句  
      print(query)  

      # 执行查询  
      response = es.search(index=index_name, body=query1)  

      # 打印查询结果  
      print(response)
~~~



### 10、es分页问题解决方案

~~~~
select * from   limit 0,10
                      10,10
                      20,10
                      990,10
                      9990,10
                      
                                       
   select * from   where id>=9990 order by id asc limit 0,10  
~~~~



1. 原理层面理解
   - Elasticsearch（ES）的分页是基于 from - size 机制。from 参数表示从第几条结果开始返回，size 参数表示返回的结果数量。例如，要获取第 11 - 20 条结果，from 为 10，size 为 10。但是当 from 很大时，比如查询第 10000 页（假设每页 10 条记录，from 为 99990），ES 需要在内存中对大量的数据进行排序、跳过前面的结果等操作，这会导致性能下降。
2. 优化策略
   - 使用 scroll API（适用于深度分页和大数据量导出场景）
     - **原理**：scroll API 不是为了实时用户请求而设计的，而是用于对大量数据进行处理，比如数据迁移、全量数据导出等。它的工作方式是在初始请求时创建一个 “快照”，这个快照包含了符合查询条件的所有数据。后续的请求通过传递上一次请求返回的 scroll_id 来获取下一批数据，就好像在这个 “快照” 上进行滚动查看一样。
     - **示例代码**：

```python
from elasticsearch import Elasticsearch
es = Elasticsearch()
# 初始查询，创建scroll
query = {
    "query": {
        "match_all": {}
    },
    "size": 1000,
    "scroll": "1m"  # 设置滚动有效期为1分钟
}
res = es.search(index="your_index", body=query)
scroll_id = res.get("_scroll_id")
hits = res.get("hits", {}).get("hits", [])
# 循环获取后续数据
while len(hits) > 0:
    for hit in hits:
        print(hit)
    res = es.scroll(scroll_id=scroll_id, scroll="1m")
    scroll_id = res.get("_scroll_id")
    hits = res.get("hits", {}).get("hits", [])
```

- 采用 search_after（适用于实时用户请求的分页场景）
  - **原理**：search_after 是基于上一条结果的排序值来获取下一页数据的。这就要求查询必须有一个唯一且有序的排序字段。它避免了像 from - size 那样需要跳过大量数据的操作，因为它是从已知的最后一条记录开始查找下一页的。
  - **示例代码（以按照时间戳排序为例）**：

```python
query = {
    "query": {
        "match_all": {}
    },
    "size": 10,
    "sort": [
        {"timestamp": "asc"}
    ]
}
res = es.search(index="your_index", body=query)
hits = res.get("hits", {}).get("hits", [])
last_sort_value = hits[-1].get("sort")
# 下一页查询
query_next_page = {
    "query": {
        "match_all": {}
    },
    "size": 10,
    "search_after": last_sort_value,
    "sort": [
        {"timestamp": "asc"}
    ]
}
res_next_page = es.search(index="your_index", body=query_next_page)
```

- 优化索引结构（提升整体查询性能，间接有利于分页）

  - **原理**：合理的索引结构可以减少查询和分页时需要扫描的数据量。例如，对于经常用于过滤和排序的字段设置合适的索引类型（如 keyword 类型用于精确匹配，date 类型用于日期排序等）。

  - 示例

    ：如果有一个商品索引，商品名称字段（

    ```
    product_name
    ```

    ）经常用于搜索和分页排序，应该将其定义为合适的索引类型。

    - 对于精确搜索较多的情况，可以定义为`keyword`类型：

```json
{
    "mappings": {
        "properties": {
            "product_name": {
                "type": "keyword"
            }
        }
    }
}
```

- 如果需要对名称进行全文搜索和部分匹配，并且也可能用于排序，可以使用`text`类型并设置合适的分析器，同时设置`fielddata`为`true`（注意`fielddata`会消耗较多内存）用于排序：

```json
{
    "mappings": {
        "properties": {
            "product_name": {
                "type": "text",
                "analyzer": "standard",
                "fielddata": true
            }
        }
    }
}
```

### 11、es数据同步的方式（面试题了解）

#### Logstash 方式

- 原理
  - Logstash 是一个开源的数据收集引擎，它可以从多种数据源（包括 MySQL）读取数据，然后将数据转换并输出到其他目标（如 Elasticsearch）。Logstash 通过输入插件（如`jdbc`插件用于连接 MySQL）获取数据，然后利用过滤器插件（可用于数据清洗、转换等操作）对数据进行处理，最后通过输出插件将数据发送到 Elasticsearch。
- 示例配置（以将 MySQL 数据同步到 ES 为例）
  - 首先，需要安装 Logstash 并确保其可以正常运行。然后创建一个 Logstash 配置文件（例如`mysql_to_es.conf`），内容如下：

```plaintext
input {
  jdbc {
    # MySQL连接配置
    jdbc_connection_string => "jdbc:mysql://your_mysql_host:3306/your_database?user=your_user&password=your_password"
    # 执行的SQL查询语句，这里是获取所有数据，可根据实际需求修改
    statement => "SELECT  name FROM doctor union all select name from news"
    jdbc_driver_library => "path/to/mysql-connector-java.jar"
    jdbc_driver_class => "com.mysql.jdbc.Driver"
    schedule => "*/5 * * * *"  # 每5分钟执行一次查询，可调整
  }
}
filter {
  # 可以在这里添加数据过滤和转换逻辑，例如修改字段名、类型转换等
}
output {
  elasticsearch {
    # ES主机和端口
    hosts => ["your_es_host:9200"]
    # ES索引名称，可根据实际需求修改
    index => "your_index_name"
    document_type => "_doc"  # ES 7.x之后可以使用默认的_doc类型
    document_id => "%{id}"  # 假设数据中有id字段，作为ES文档的ID，可调整
  }
}
```

- 运行 Logstash 命令：`logstash -f mysql_to_es.conf`，它就会按照配置的时间间隔将 MySQL 数据同步到 Elasticsearch。

#### Canal 方式

- 原理
  - Canal 是阿里巴巴开源的一款基于 MySQL 数据库增量日志解析的工具，它可以模拟 MySQL 的从库行为，订阅 MySQL 的二进制日志（binlog）。MySQL 的主从复制就是基于 binlog 实现的，Canal 通过解析 binlog 中的事件（如插入、更新、删除操作）来获取数据的变化，然后将这些变化发送到消息队列（如 Kafka）或者直接发送到目标系统（如 Elasticsearch）。
- 示例步骤
  - 安装和配置 Canal
    - 下载 Canal 并解压，修改`canal.properties`文件配置 Canal 服务自身的参数，如端口、Zookeeper 地址（如果需要使用 Zookeeper 进行集群管理）等。
    - 然后修改`instance.properties`文件，配置要连接的 MySQL 实例信息（包括主机、端口、用户名、密码等），以及要订阅的数据库和表等信息。例如：

```plaintext
canal.instance.master.address=your_mysql_host:3306
canal.instance.dbUsername=your_user
canal.instance.dbPassword=your_password
canal.instance.defaultDatabaseName=your_database
canal.instance.filter.regex=your_database\\.your_table  # 要同步的表的正则表达式
```

- 将 Canal 数据发送到 Elasticsearch
  - Canal 本身可以将数据发送到消息队列，然后通过自定义的消费者从消息队列中获取数据并发送到 Elasticsearch。或者使用一些已经实现的工具，如`canal - elasticsearch - adapter`（如果有的话）来直接将 Canal 解析的数据发送到 Elasticsearch。其核心逻辑是监听 Canal 解析的事件，对于插入事件，将新数据插入到 ES；对于更新事件，在 ES 中更新对应的文档；对于删除事件，在 ES 中删除对应的文档。

1. 使用自定义程序（通过 JDBC 和 ES API）
   - 原理
     - 通过编程语言（如 Java、Python）编写程序，利用 MySQL 的 JDBC 驱动连接到 MySQL 数据库进行数据查询，同时使用 Elasticsearch 的客户端 API（如 Java 中的`RestHighLevelClient`，Python 中的`elasticsearch`库）将数据发送到 Elasticsearch。这种方式最为灵活，可以根据具体的业务逻辑和数据同步要求进行定制化开发。
   - 示例（以 Python 为例）
     - 首先，安装`pymysql`（用于连接 MySQL）和`elasticsearch`（用于连接 ES）库。
     - 示例代码如下：

### 12、es常见面试题

~~~
一主多重  3台
主添加，修改，删除操作的是服
查询重
~~~

#### es脑裂

脑裂，也被称为集群分区，指的是在 Elasticsearch 集群中，原本应该作为一个整体协同工作的节点，由于某些原因被分割成了多个独立的小集群。这些小集群各自认为自己是完整的集群，从而导致数据不一致、操作冲突等问题，严重影响集群的正常运行。

产生原因

网络问题

- 网络抖动、丢包、延迟过高或者网络设备故障等，都可能导致节点之间的通信中断。当部分节点之间无法正常通信时，它们就可能各自形成独立的小集群，进而引发脑裂问题。例如，在一个跨机房的 ES 集群中，机房之间的网络链路出现故障，就可能导致不同机房的节点形成各自的集群。

节点负载过高

- 当某个节点的 CPU、内存、磁盘 I/O 等资源被过度占用时，该节点可能会出现响应迟缓甚至无响应的情况。其他节点无法与该节点正常通信，就可能错误地认为该节点已经失效，从而重新选举主节点，形成多个主节点并存的局面，引发脑裂。

配置错误

- 错误的集群配置参数可能会导致节点之间的通信和协调出现问题。例如，`discovery.zen.minimum_master_nodes` 参数设置不合理，如果设置得太小，就容易导致多个节点都认为自己可以成为主节点，从而引发脑裂。

影响

数据不一致

- 不同的小集群可能会对相同的数据进行不同的操作，导致数据在各个小集群之间出现不一致的情况。例如，一个小集群可能对某条数据进行了更新操作，而另一个小集群却没有收到这个更新，仍然保留着旧的数据。

操作冲突

- 多个小集群可能会同时对集群资源进行操作，如创建索引、删除文档等，从而导致操作冲突。这些冲突可能会导致数据丢失、索引损坏等问题，严重影响集群的可用性。

集群不稳定

- 脑裂问题会使集群处于不稳定的状态，可能会频繁地进行主节点选举、数据同步等操作，消耗大量的系统资源，降低集群的性能和响应速度。

解决办法

合理设置 `discovery.zen.minimum_master_nodes` 参数

该参数用于指定选举主节点时所需的最少主节点数量。一般建议将其设置为 `(master_eligible_nodes / 2) + 1`，其中 `master_eligible_nodes` 表示具有主节点选举资格的节点数量。例如，如果有 3 个具有主节点选举资格的节点，那么 `discovery.zen.minimum_master_nodes` 应设置为 2。这样可以避免在网络分区时出现多个主节点并存的情况。

```yaml
discovery.zen.minimum_master_nodes: 2
```

优化网络环境

- 确保集群节点之间的网络稳定可靠，减少网络抖动、丢包和延迟。可以通过升级网络设备、优化网络拓扑结构、使用专线连接等方式来提高网络质量。同时，定期对网络进行监控和维护，及时发现和解决网络问题。

监控节点资源使用情况

- 实时监控节点的 CPU、内存、磁盘 I/O 等资源使用情况，当发现某个节点的资源使用率过高时，及时进行处理。可以通过增加硬件资源、优化查询语句、调整集群配置等方式来降低节点的负载。

采用仲裁机制

- 可以引入第三方仲裁节点（如 ZooKeeper）来协助进行主节点选举和集群协调。仲裁节点可以在节点之间发生通信故障时，提供一个统一的决策依据，避免出现多个主节点并存的情况。

  

#### es集群问题，什么是 Elasticsearch 中的分片和副本？它们的作用是什么？

~~~
1TB左右，搭建两台es集群。
假设一篇新闻文章包含标题、正文等内容，平均每条新闻数据大小约为 2KB。则 1TB 能存储的新闻文章数量大约为5.4 亿条
- **分片**：分片是索引的物理组成部分，一个索引可以被分成多个分片，分布在不同的节点上。分片的作用是实现数据的分布式存储和并行处理，提高数据的读写性能和可扩展性。
- **副本**：副本是分片的复制，每个分片可以有多个副本。副本的作用是提高数据的可用性和容错性，当某个节点出现故障时，副本可以替代主分片继续提供服务。
~~~

#### 如何确定 Elasticsearch 集群中分片和副本的数量？

~~~
- **分片数量**：分片数量的确定需要考虑数据量、节点数量和查询性能等因素。一般来说，每个分片的大小建议控制在 10GB - 50GB 之间。可以根据数据量估算所需的分片数量，例如，如果预计数据量为 1TB，每个分片大小为 20GB，则需要 50 个分片。同时，要确保每个节点上的分片数量相对均衡，避免出现热点问题。
- **副本数量**：副本数量的确定需要考虑数据的可用性和容错性要求。增加副本数量可以提高数据的可用性，但会占用更多的磁盘空间和网络带宽。一般来说，建议设置 1 - 2 个副本。对于关键业务系统，可以适当增加副本数量。
~~~

#### 如何处理 Elasticsearch 集群中的数据丢失问题？

~~~
检查副本：如果有副本存在，可以通过将副本提升为主分片来恢复数据。Elasticsearch 会自动处理副本的提升和重新分配。
从备份恢复：如果有数据备份，可以使用备份文件进行数据恢复。可以使用 Elasticsearch 的快照和恢复功能，将快照恢复到集群中。
检查日志和监控数据：查看 Elasticsearch 的日志文件和监控数据，找出数据丢失的原因，如节点故障、磁盘损坏等，并进行相应的处理，避免类似问题再次发生。
~~~

  

混合检索

~~~python
import os
import json
import numpy as np
import faiss
from elasticsearch import Elasticsearch
from langchain.embeddings.dashscope import DashScopeEmbeddings
import pandas as pd
from typing import List, Dict, Tuple, Optional

class HybridRAGSystem:
    def __init__(self, 
                 es_host: str = "localhost", 
                 es_port: int = 9200,
                 index_name: str = "hybrid_rag_index",
                 faiss_index_path: str = "faiss_index.bin",
                 dashscope_api_key: Optional[str] = None,
                 embedding_model: str = "text-embedding-v2"):
        """
        初始化混合检索RAG系统，使用DashScopeEmbeddings作为向量模型
        
        Args:
            es_host: Elasticsearch主机地址
            es_port: Elasticsearch端口
            index_name: Elasticsearch索引名称
            faiss_index_path: FAISS索引保存路径
            dashscope_api_key: 阿里云DashScope API密钥，若为None则从环境变量获取
            embedding_model: DashScope使用的嵌入模型名称
        """
        # 初始化Elasticsearch客户端
        self.es = Elasticsearch([f"http://{es_host}:{es_port}"])
        self.index_name = index_name
        
        # 初始化DashScope嵌入模型
        self.api_key = dashscope_api_key or os.getenv("DASHSCOPE_API_KEY")
        if not self.api_key:
            raise ValueError("请提供DashScope API密钥或设置DASHSCOPE_API_KEY环境变量")
            
        self.embedding_model = DashScopeEmbeddings(
            model=embedding_model,
            dashscope_api_key=self.api_key
        )
        
        # 获取嵌入维度 - DashScope的text-embedding-v2模型输出维度为1536
        # 对于其他模型可能需要调整
        self.embedding_dim = 1536  # 默认值，根据实际模型可能需要修改
        
        # 初始化FAISS索引
        self.faiss_index_path = faiss_index_path
        self.faiss_index = self._load_or_create_faiss_index()
        
        # 文档ID到内容的映射
        self.doc_id_to_content = self._load_doc_id_mapping()
        
        # 确保Elasticsearch索引存在
        self._create_es_index_if_not_exists()
    
    def _create_es_index_if_not_exists(self):
        """创建Elasticsearch索引（如果不存在）"""
        if not self.es.indices.exists(index=self.index_name):
            mapping = {
                "mappings": {
                    "properties": {
                        "content": {"type": "text", "analyzer": "standard"},
                        "title": {"type": "text", "boost": 1.5},
                        "doc_id": {"type": "keyword"},
                        "embedding": {"type": "dense_vector", "dims": self.embedding_dim}
                    }
                }
            }
            self.es.indices.create(index=self.index_name, body=mapping)
            print(f"创建Elasticsearch索引: {self.index_name}")
        else:
            print(f"Elasticsearch索引已存在: {self.index_name}")
    
    def _load_or_create_faiss_index(self):
        """加载已存在的FAISS索引或创建新的"""
        if os.path.exists(self.faiss_index_path):
            index = faiss.read_index(self.faiss_index_path)
            print(f"加载FAISS索引，包含 {index.ntotal} 个文档")
            return index
        else:
            # 创建一个新的FAISS索引 (L2距离)
            index = faiss.IndexFlatL2(self.embedding_dim)
            print(f"创建新的FAISS索引，维度: {self.embedding_dim}")
            return index
    
    def _load_doc_id_mapping(self) -> Dict[str, Dict]:
        """加载文档ID到内容的映射"""
        mapping_path = f"{os.path.splitext(self.faiss_index_path)[0]}_mapping.json"
        if os.path.exists(mapping_path):
            with open(mapping_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {}
    
    def _save_doc_id_mapping(self):
        """保存文档ID到内容的映射"""
        mapping_path = f"{os.path.splitext(self.faiss_index_path)[0]}_mapping.json"
        with open(mapping_path, 'w', encoding='utf-8') as f:
            json.dump(self.doc_id_to_content, f, ensure_ascii=False, indent=2)
    
    def add_documents(self, documents: List[Dict[str, str]]):
        """
        添加文档到检索系统
        
        Args:
            documents: 文档列表，每个文档应包含"title"和"content"字段
        """
        if not documents:
            print("没有文档可添加")
            return
        
        # 为每个文档生成唯一ID
        doc_ids = [f"doc_{len(self.doc_id_to_content) + i}" for i in range(len(documents))]
        
        # 生成文档嵌入 - 组合标题和内容
        texts = [f"{doc.get('title', '')} {doc['content']}" for doc in documents]
        embeddings = self.embedding_model.embed_documents(texts)
        
        # 添加到FAISS索引
        self.faiss_index.add(np.array(embeddings, dtype=np.float32))
        
        # 添加到Elasticsearch
        for doc_id, doc, embedding in zip(doc_ids, documents, embeddings):
            doc_body = {
                "doc_id": doc_id,
                "title": doc.get("title", ""),
                "content": doc["content"],
                "embedding": embedding
            }
            
            self.es.index(index=self.index_name, id=doc_id, body=doc_body)
            
            # 更新文档映射
            self.doc_id_to_content[doc_id] = {
                "title": doc.get("title", ""),
                "content": doc["content"]
            }
        
        # 保存索引和映射
        faiss.write_index(self.faiss_index, self.faiss_index_path)
        self._save_doc_id_mapping()
        
        print(f"已添加 {len(documents)} 个文档到检索系统")
    
    def search_elasticsearch(self, query: str, top_k: int = 5) -> List[Tuple[str, float, Dict]]:
        """
        使用Elasticsearch进行文本检索
        
        Args:
            query: 检索查询
            top_k: 返回的结果数量
            
        Returns:
            包含(doc_id, 分数, 文档内容)的元组列表
        """
        query_body = {
            "query": {
                "multi_match": {
                    "query": query,
                    "fields": ["title^1.5", "content"],
                    "type": "best_fields",
                    "fuzziness": "AUTO"
                }
            },
            "size": top_k
        }
        
        response = self.es.search(index=self.index_name, body=query_body)
        hits = response["hits"]["hits"]
        
        results = []
        for hit in hits:
            doc_id = hit["_id"]
            score = hit["_score"]
            doc = self.doc_id_to_content.get(doc_id, {})
            results.append((doc_id, score, doc))
        
        return results
    
    def search_faiss(self, query: str, top_k: int = 5) -> List[Tuple[str, float, Dict]]:
        """
        使用FAISS进行向量相似性检索
        
        Args:
            query: 检索查询
            top_k: 返回的结果数量
            
        Returns:
            包含(doc_id, 分数, 文档内容)的元组列表
        """
        if self.faiss_index.ntotal == 0:
            return []
        
        # 生成查询嵌入
        query_embedding = self.embedding_model.embed_query(query)
        query_embedding = np.array([query_embedding], dtype=np.float32)
        
        # 搜索FAISS索引
        distances, indices = self.faiss_index.search(query_embedding, top_k)
        
        results = []
        doc_ids = list(self.doc_id_to_content.keys())
        for i, idx in enumerate(indices[0]):
            if idx < 0 or idx >= len(doc_ids):
                continue
                
            doc_id = doc_ids[idx]
            distance = distances[0][i]
            # 转换距离为分数（值越大越好）
            score = 1.0 / (1.0 + distance)  # 简单的距离到分数转换
            doc = self.doc_id_to_content.get(doc_id, {})
            results.append((doc_id, score, doc))
        
        return results
    
    def hybrid_search(self, query: str, top_k: int = 5, es_weight: float = 0.5, faiss_weight: float = 0.5) -> List[Tuple[str, float, Dict]]:
        """
        混合Elasticsearch和FAISS的检索结果
        
        Args:
            query: 检索查询
            top_k: 最终返回的结果数量
            es_weight: Elasticsearch结果的权重
            faiss_weight: FAISS结果的权重
            
        Returns:
            包含(doc_id, 混合分数, 文档内容)的元组列表，按分数降序排列
        """
        # 执行两种检索
        es_results = self.search_elasticsearch(query, top_k * 2)
        faiss_results = self.search_faiss(query, top_k * 2)
        
        # 归一化分数
        if es_results:
            max_es_score = max(score for _, score, _ in es_results)
            min_es_score = min(score for _, score, _ in es_results)
            es_score_range = max_es_score - min_es_score if max_es_score != min_es_score else 1
        else:
            es_score_range = 1
            
        if faiss_results:
            max_faiss_score = max(score for _, score, _ in faiss_results)
            min_faiss_score = min(score for _, score, _ in faiss_results)
            faiss_score_range = max_faiss_score - min_faiss_score if max_faiss_score != min_faiss_score else 1
        else:
            faiss_score_range = 1
        
        # 合并结果并计算混合分数
        result_dict = {}
        
        # 添加Elasticsearch结果
        for doc_id, score, doc in es_results:
            # 归一化到0-1范围
            normalized_score = (score - min_es_score) / es_score_range if es_score_range > 0 else 0
            weighted_score = normalized_score * es_weight
            result_dict[doc_id] = {
                "score": weighted_score,
                "doc": doc,
                "es_score": score,
                "faiss_score": None
            }
        
        # 添加FAISS结果
        for doc_id, score, doc in faiss_results:
            # 归一化到0-1范围
            normalized_score = (score - min_faiss_score) / faiss_score_range if faiss_score_range > 0 else 0
            weighted_score = normalized_score * faiss_weight
            
            if doc_id in result_dict:
                result_dict[doc_id]["score"] += weighted_score
                result_dict[doc_id]["faiss_score"] = score
            else:
                result_dict[doc_id] = {
                    "score": weighted_score,
                    "doc": doc,
                    "es_score": None,
                    "faiss_score": score
                }
        
        # 按混合分数排序并返回前k个结果
        sorted_results = sorted(
            result_dict.items(),
            key=lambda x: x[1]["score"],
            reverse=True
        )[:top_k]
        
        # 格式化输出
        final_results = []
        for doc_id, data in sorted_results:
            final_results.append((doc_id, data["score"], data["doc"]))
        
        return final_results
    
    def load_documents_from_csv(self, csv_path: str, title_col: str = "title", content_col: str = "content"):
        """从CSV文件加载文档"""
        try:
            df = pd.read_csv(csv_path)
            if title_col not in df.columns or content_col not in df.columns:
                raise ValueError(f"CSV文件必须包含 '{title_col}' 和 '{content_col}' 列")
            
            documents = []
            for _, row in df.iterrows():
                documents.append({
                    "title": str(row[title_col]),
                    "content": str(row[content_col])
                })
            
            self.add_documents(documents)
            return len(documents)
        except Exception as e:
            print(f"从CSV加载文档失败: {str(e)}")
            return 0


# 示例用法
if __name__ == "__main__":
    # 初始化混合检索系统
    # 请确保已设置DASHSCOPE_API_KEY环境变量或直接传入api_key参数
    rag_system = HybridRAGSystem(
        # dashscope_api_key="your_api_key_here"  # 可选，若未设置环境变量则需提供
    )
    
    # 示例文档
    sample_documents = [
        {
            "title": "Python基础教程",
            "content": "Python是一种高级编程语言，由Guido van Rossum于1989年圣诞节期间开发。它以简洁明了的语法著称，适合初学者学习。Python支持多种编程范式，包括面向对象、命令式、函数式和过程式编程。"
        },
        {
            "title": "Elasticsearch入门",
            "content": "Elasticsearch是一个分布式、RESTful风格的搜索和数据分析引擎。它能够解决不断涌现出的各种用例。作为Elastic Stack的核心，它集中存储您的数据，帮助您发现意料之中以及意料之外的情况。"
        },
        {
            "title": "FAISS向量搜索",
            "content": "FAISS是Facebook AI研究团队开发的一个高效的向量相似性搜索库。它支持多种相似性搜索方法，包括L2距离、余弦相似度等。FAISS特别适合处理大规模的向量数据集，可以在毫秒级时间内完成搜索。"
        },
        {
            "title": "RAG技术简介",
            "content": "RAG（检索增强生成）是一种结合了信息检索和生成式AI的技术。它的基本思想是，在生成回答之前，先从知识库中检索相关的信息，然后基于这些信息生成更准确、更可靠的回答。RAG可以有效减少大语言模型的幻觉问题。"
        },
        {
            "title": "DashScope服务",
            "content": "DashScope是阿里云提供的一站式AI服务平台，提供了丰富的预训练模型和API服务，包括文本生成、图像生成、语音识别等。开发者可以通过简单的API调用，快速集成AI能力到自己的应用中。"
        }
    ]
    
    # 添加示例文档
    rag_system.add_documents(sample_documents)
    
    # 测试检索
    query = "什么是RAG技术？它如何工作？"
    print(f"查询: {query}\n")
    
    # Elasticsearch检索结果
    es_results = rag_system.search_elasticsearch(query, top_k=3)
    print("=== Elasticsearch检索结果 ===")
    for i, (doc_id, score, doc) in enumerate(es_results, 1):
        print(f"{i}. 分数: {score:.4f}, 标题: {doc.get('title', '')}")
        print(f"   内容: {doc.get('content', '')[:100]}...\n")
    
    # FAISS检索结果
    faiss_results = rag_system.search_faiss(query, top_k=3)
    print("=== FAISS检索结果 ===")
    for i, (doc_id, score, doc) in enumerate(faiss_results, 1):
        print(f"{i}. 分数: {score:.4f}, 标题: {doc.get('title', '')}")
        print(f"   内容: {doc.get('content', '')[:100]}...\n")
    
    # 混合检索结果
    hybrid_results = rag_system.hybrid_search(query, top_k=3)
    print("=== 混合检索结果 ===")
    for i, (doc_id, score, doc) in enumerate(hybrid_results, 1):
        print(f"{i}. 混合分数: {score:.4f}, 标题: {doc.get('title', '')}")
        print(f"   内容: {doc.get('content', '')[:100]}...\n")
    
~~~



面试话术

~~~
首页搜索功能，可以根据医生、知识、药品等不同的类型进行搜索，其中有医生表（20多万）、知识表（200多万）、药品表等需要进行多表查询，like模糊查询用不到索引，union all几张表合并查询，开始数据量小的时候性能还行，数据量逐渐增多，显示结果需要4-5秒。后来就选用es优化，es底层采用倒排索引实现，mysql在用不到索引的情况下查询是先定位表再定位行。es是用ik或者jeba分词库将文章做分词，用分词做key,文档id、出现的次数、出现的位置做value，存入到一个hashmap中。查询的时候直接定位到文章返回。并且es支持分步式、对全文检索基于相似度算法优化。采用docker容器式部署，用docker pull拉取镜像，docker run运行。用python的es模块连接。es常用的数据类型有text、keyword、interge、bool、date、array、binary、object等。支持get\post\put\delete等请求方式。语法丰富支持区间查询，排序，and or等条件查询。在使用的过程中需要时时同步Mysql中的数据到es,我采用的是binlogstreamReader实现的，监听mysql的binlog日志，用re正则匹配表，监听insert \update\delete这三个事件，同步更新到es中。es在使用的过程中也有问题，from size深分页越来越慢，可以用scroll API进行优化，对大量数据进行处理，比如数据迁移、全量数据导出等。它的工作方式是在初始请求时创建一个 “快照”，这个快照包含了符合查询条件的所有数据。后续的请求通过传递上一次请求返回的 scroll_id 来获取下一批数据，就好像在这个 “快照” 上进行滚动查看一样，所以速度快。单个满足不了也可以通过分步式集群来解决，一般1T左右的数据需要搭建2台es,可以通过分片来实现数据的分布式存储和并行处理，提高数据的读写性能和可扩展性。每个分片可以有多个副本。副本的作用是提高数据的可用性和容错性，当某个节点出现故障时，副本可以替代主分片继续提供服务。
~~~

AI问答

~~~python
1.创建一个虚拟环境
qianwen
deepseek本地化部署

openai接口进行交互

2.读取Pdf、word、markdown三种类型文件
3.数据处理（归一化、缺失值、表格、图像）
4.切割向量化
5.搜索  

from ollama import Client
client = Client(
  host='http://localhost:11434'  #大模型所在服务器的地址  
)

response = client.chat(model='nezahatkorkmaz/deepseek-v3', messages=[
 {
      'role': 'system',
      'content': '你是一个乐于助人的助手'
 },
  {
    'role': 'user',
    'content': '1+1=?',
  },
])

print(response['message']['content'])

~~~



~~~
基座模型选择，哪个版本，什么参数，需要的硬件资源

药品的检索{“头孢”:"功能，成本"}

1.数据收集
   爬虫（request+bs4/xpath+threading）、模型蒸馏(提示词)、业务中获取（从哪个表中获取的是什么数据）
   mysql药品表
   id  名称  功效  价格   描述
   
   pdf
   word
   markdown
   
2.数据处理
{“头孢”:"功能，成本"},
{“头孢”:"成份"},
{“头孢”:"说明"}


3.切割向量化
4.搜索
5.调用prompt模型处理
6.rag评估
7.优化
es混合检索
class Myfaiss():
   pass
   
class MyEs():
   pass
   
   
res1 = Myfaiss.search(input)
res2 = MyEs.search(input)
归一化，排序返回5条
prompt=""



多线程

import thread

def task(url):
    requets.get()
    
for i in range(10):
   
  url="asfsdf.com/page="+i
  task(url)
	thread = thread(target=task,args=(url))
	
	
~~~

### .对于 RAG 系统，有哪些关键的评估指标

#### **准确率（Accuracy）**：回答正确的比例。

首先检查预测结果和真实结果的数量是否一致，如果不一致则抛出异常。然后，遍历预测结果和真实结果，比较每个对应的元素是否相等，如果相等则正确计数加 1。最后，计算正确计数与预测结果总数的比例，得到准确率。

```python
def calculate_accuracy(predictions, ground_truth):
    # 确保预测结果和真实结果的数量一致
    if len(predictions)!= len(ground_truth):
        raise ValueError("预测结果和真实结果的数量必须相同")

    correct_count = 0
    for pred, gt in zip(predictions, ground_truth):
        # 简单比较预测结果和真实结果是否相等
        if pred == gt:
            correct_count += 1

    # 计算准确率
    accuracy = correct_count / len(predictions)
    return accuracy

# 示例用法
#预测数据
predictions = ["北京", "卢浮宫", "凡尔赛宫"]
#实际数据
ground_truth = ["埃菲尔铁塔", "卢浮宫", "凡尔赛宫"]
accuracy = calculate_accuracy(predictions, ground_truth)
print(f"准确率: {accuracy:.2f}")
```

#### F1 值（F1 - Score）**：综合考虑精确率和召回率。

使用了`sklearn.metrics`模块中的`precision_score`、`recall_score`和`f1_score`函数来计算精确率、召回率和 F1 值。`average='macro'`参数表示计算宏平均，即对每个类别分别计算指标，然后取平均值。获取平均值采用调和平均数

调和平均数是因为它能平衡地考虑两者的影响，避免只关注其中一个指标而忽视另一个指标。相比于简单的算术平均数，调和平均数对于较小值更为敏感，能更突出地反映出精确率和召回率之间的平衡关系，从而更全面、准确地评估模型的性能。例如，当精确率很高但召回率很低，或者召回率很高但精确率很低时，通过调和平均数计算得到的 F1 值就会较低，能很好地体现出模型在这两个方面的综合表现不佳。

```python
from sklearn.metrics import precision_score, recall_score, f1_score

def calculate_f1(predictions, ground_truth):
    # 计算精确率
    precision = precision_score(ground_truth, predictions, average='macro')
    # 计算召回率
    recall = recall_score(ground_truth, predictions, average='macro')
    # 计算F1值
    f1 = f1_score(ground_truth, predictions, average='macro')

    print(f"精确率: {precision:.2f}")
    print(f"召回率: {recall:.2f}")
    print(f"F1值: {f1:.2f}")

    return f1

# 示例用法
predictions = ["埃菲尔铁塔", "卢浮宫", "凡尔赛宫", "埃菲尔铁塔"]
ground_truth = ["埃菲尔铁塔", "卢浮宫", "凡尔赛宫", "大本钟"]
calculate_f1(predictions, ground_truth)
```

#### 平均倒数排名（MRR）**：衡量检索结果中第一个正确答案的排名。

MRR是一种用于评估信息检索系统或问答系统性能的指标，主要衡量的是检索结果中第一个正确答案的排名位置的倒数的平均值

```python
def calculate_mrr(query_results):
    """
    计算平均倒数排名（MRR）。

    参数:
    query_results (dict): 一个字典，键是查询问题，值是一个包含正确答案排名的列表。

    返回:
    float: 平均倒数排名（MRR）。
    """
    total_reciprocal_rank = 0.0
    for query, ranks in query_results.items():
        # 找到第一个正确答案的排名
        for rank in ranks:
            if rank > 0:
                total_reciprocal_rank += 1.0 / rank
                break
    mrr = total_reciprocal_rank / len(query_results)
    return mrr

# 示例用法
query_results = {
    "问题1": [3, 0, 0],  # 第一个正确答案在第3位
    "问题2": [1, 0, 0],  # 第一个正确答案在第1位
    "问题3": [2, 0, 0]   # 第一个正确答案在第2位
}
mrr = calculate_mrr(query_results)
print(f"平均倒数排名（MRR）: {mrr:.4f}")
```

### 优化

关键字提取

~~~
问题过长无效数据过多，用ik、jieba、模型提取关键字
TF-IDF 加权法
原理：计算词语在当前文档中的词频（TF）与在整个语料库中的逆文档频率（IDF），TF-IDF 值越高，代表词语对当前文档的 “区分度” 越强，作为关键字的可能性越大。
适用场景：从单篇文档中提取核心词（如 RAG 中对单篇文档的 “摘要关键字” 提取），常结合阈值筛选（如取 Top N 个高值词）。
TextRank 算法
原理：基于 PageRank 的图模型，将文本中的词语视为节点，通过 “共现关系”（如在窗口内共同出现）构建边，计算节点的权重（重要性），权重高的词作为关键字。
优势：无需全局语料库，仅依赖单篇文档的内部结构，适合长文本（如论文、报告）的关键字提取；可提取短语（通过合并相邻高权重词）。
工具：TextRank4ZH（中文）、sumy（支持 TextRank）。
~~~

语义压缩

~~~
对问题或者答案摘要处理
~~~

多路召回

~~~
改写问题
用户提交问题-》让大模型写提示词，基于这个问题生成5个不同的问题，用6个问题搜索，答案的合并
数据预处理：构建知识库  doc1  基于知识库生成100个问题  doc2,用户输入问题，查询doc2，获取同类问题，通过doc1获取答案，答案合并
~~~

混合检索

重构memory

~~~
多轮对话添加memory，轮数1-30轮  31 最近5轮
memory = ()
memory.add_user_message("")
memory.add_ai_message()

list=[]
for i in memory:
    i.types  == ai_message:
 list[-1,6] 
 
 redis.set('ask12',[{"user":'','ai':''}])

~~~



