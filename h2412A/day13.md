### 1.llm介绍及技术发展

~~~
机器学习-》深度学习-》nlp自然语言处理-》LLM
~~~

llm

~~~
prompt提示词工程
RAG知识库
functioncall  外部调用
agent   智能体
~~~

### 2.问答案例

~~~python
# 1、导入大模型的类
from langchain_community.llms import Tongyi
# 实例化
llm = Tongyi()
# 调用通义千问
ret =  llm.invoke("今天北京多少度")
print(ret)
~~~

### 3.prompt提示词工程

1.定义角色

2.限制输入输出

3.案例（mysql、requests接口中获取）

4.调用外部接口

~~~python
# 1导入prompt的类
from langchain.prompts import PromptTemplate
# 导入通义大模型
from langchain_community.llms import Tongyi
content =requests.get("http://.com/allcity?data="+str(time.time()))
text=content.text()
# 定义一个模板
pp = "你是一个天气预报助手，限制用户只能输入城市，如果输入其他直接返回没有此城市，无法获取天气信息，如果用户输入的是天气请根据以下信息判断"+text+"请你根据输入的城市，返回今天多少度，{county}今天多少度？"
# 实例化模板类
promptTemplate = PromptTemplate.from_template(pp)
# 输入
#ins = input("请输入城市名：")
ins = "北京"
# 生成prompt
prompt = promptTemplate.format(county=ins)
print(prompt)

# 实例化通义大模型
tongyi = Tongyi()
ret = tongyi.invoke(prompt)
print(ret)
~~~

### 4.rag基于本地知识库的问答

模型会产生幻觉问题，回答不精准，通用领域

模型本地化微调
外挂知识库

rag流程

1.数据获取
 频率：（定时获取（celery）、时时获取(websocket)、一次性获取）
 方式：人工标注、模型蒸馏、爬虫（多线程）、mysql、百度买的数据(requests)、读取文档

2.数据处理
   正则、numpy、pandas数据处理、opencv图片识别、归一化、json格式化

3.切割
段落、字符数、token、语义

4.向量化存储

~~~

#### 5.6.1 Chroma

Chroma向量数据库（也称为ChromaDB）是一个开源的向量数据库，主要用于AI和机器学习场景。以下是关于Chroma的详细介绍：

1. 主要功能
   - ChromaDB主要用于存储和查询向量数据，这些数据通常是通过嵌入（embedding）算法从文本、图像等数据转换而来的。
   - 它的设计目标是简化大模型应用的构建过程，允许开发者轻松地将知识、事实和技能等文档整合进大型语言模型（LLM）中。
2. 特点
   - **轻量级**：ChromaDB是一个基于向量检索库实现的轻量级向量数据库。
   - **易用性**：提供简单的API，易于集成和使用。
   - **功能丰富**：支持存储嵌入及其元数据、嵌入文档和查询、搜索嵌入等功能。
   - **集成**：可以直接插入LangChain、LlamaIndex、OpenAI等。
   - **多语言支持**：包括Python和JavaScript客户端SDK。
   - **开源**：采用Apache 2.0开源许可。
3. 性能
   - Chroma使用高效的索引结构，如倒排索引、KD-树或基于图的索引，以加快向量搜索速度。
   - 它支持多种向量相似度度量标准，包括欧氏距离、余弦相似度等，使其可以广泛应用于各种场景。
4. 使用方式
   - Chroma提供了多种使用方式，包括内存模式、client模式和Server模式，以及支持数据持久化的功能。
   - 开发者可以通过简单的API调用，创建数据集、写入数据、查询数据等。
5. 限制
   - 目前只支持CPU计算，不支持GPU加速。
   - 功能相对简单，但计划未来推出托管产品，提供无服务器存储和检索功能，支持向上和向下扩展。

总的来说，Chroma向量数据库为研究人员和开发者提供了一个有用的工具，使他们能够利用词向量来处理自然语言数据并改善各种NLP任务的性能。同时，其轻量级、易用性和功能丰富的特点也使得它成为许多项目的首选。


#### 5.6.2 Faiss

Faiss向量数据库，实际上是Facebook AI Research团队开源的一个高性能的向量相似性搜索库，主要用于处理大规模向量数据集并快速搜索最相似的向量。以下是关于Faiss的详细概述：

1. 基本信息

- **开发单位**：Facebook AI Research
- **主要功能**：在大规模向量数据集中进行快速相似性搜索
- **应用领域**：广泛应用于图像搜索、文本搜索、推荐系统等

2. 主要特性

- **高性能**：Faiss通过优化索引结构和并行计算能力，在大规模数据上实现快速搜索。
- **多平台支持**：支持CPU和GPU两种模式，GPU模式可利用CUDA进行加速。
- **多种索引类型**：支持Flat、IVF、PQ等多种索引类型，以适应不同场景下的需求。
- **灵活性**：可以根据数据集大小和维度选择合适的算法，以及实现代价最高的计算步骤在GPU上解决线性计算问题。

3. 工作原理

- **核心思想**：将向量空间嵌入到更紧致、更容易处理的空间，同时保持原有向量间的相对位置关系。
- **过程**：一般涉及两个步骤：量化和编码。量化是通过聚类或其他技术将向量量化为索引中的桶，编码则是将量化后的向量进行编码以节省存储空间。

4. 索引类型

- **暴力搜索索引（精确）**：在CPU或GPU上使用基于余弦相似度或欧式距离的全量计算，寻找最相近的向量。
- **逼近索引（近似）**：借助聚类或其他技术做相似度近似计算，结果通常不精确但计算上更高效。

5. 安装和使用

- **安装**：可以通过pip或conda进行安装，支持CPU和GPU两种模式。
- **使用**：包括创建索引、添加向量到索引、进行相似性搜索等基本操作。Faiss还支持其他高级功能，如聚类、PQ索引等。

6. 性能分析

- Faiss在相似性搜索方面表现出色，主要得益于其优化的索引结构和并行计算能力。

7. 应用场景

- Faiss广泛应用于推荐系统、信息检索、语义搜索、计算机视觉等现实任务中。

综上所述，Faiss向量数据库是一个功能强大、性能卓越的向量相似性搜索库，适用于处理大规模向量数据集并进行快速相似性搜索。



#### 5.6.3 Milvus

Milvus是一个开源的向量数据库，由Zilliz公司发起并维护。它专为处理非结构化数据而设计，能够存储、检索和分析大量的向量数据。以下是关于Milvus的详细介绍：

一、基本概述

- **名称由来**：Milvus的名字来源于拉丁语，意为“一万”，象征着其处理大规模数据集的能力。
- **创建时间**：Milvus创建于2019年，其唯一目标是存储、索引和管理由深度神经网络和其他机器学习(ML)模型生成的大规模嵌入向量。
- **数据处理能力**：作为一个专门设计用于处理输入向量查询的数据库，Milvus能够处理万亿级别的向量索引。

二、核心特性

1. **高性能**：Milvus提供了高效的向量搜索能力，支持毫秒级的最近邻搜索，即使在亿级向量规模下也能保持高性能。
2. **高可用、高可靠**：Milvus支持在云上扩展，其容灾能力能够保证服务高可用。同时，它采用共享存储架构，存储计算完全分离，计算节点支持横向扩展。
3. **灵活性与兼容性**：Milvus与多种机器学习框架兼容，如TensorFlow、PyTorch和PaddlePaddle，可以轻松集成到现有的机器学习工作流程中。此外，它还提供了简单易用的API，支持多种编程语言，如Python、Java和Go。
4. **多索引类型**：Milvus支持多种索引类型，如FLAT、IVF、HNSW等，以适应不同的搜索性能和存储效率需求。
5. **混合查询**：Milvus支持在向量相似度检索过程中进行标量字段过滤，实现混合查询，进一步提高了召回率和搜索的灵活性。

三、系统架构

Milvus的系统架构分为四个层次：

- **接入层(Access Layer)**：由一组无状态proxy组成，对外提供用户连接的endpoint，负责验证客户端请求并合并返回结果。
- **协调服务(Coordinator Service)**：充当系统的大脑，负责分配任务给执行节点。协调服务共有四种角色，分别为root coord、data coord、query coord和index coord。
- **执行节点(Worker Node)**：负责完成协调服务下发的指令和proxy发起的数据操作语言(DML)命令。执行节点分为三种角色，分别为data node、query node和index node。
- **存储层(Storage)**：负责Milvus数据的持久化，分为元数据存储(meta store)、消息存储(log broker)和对象存储(object storage)三个部分。

四、应用场景

Milvus适用于需要处理大规模向量数据的场景，特别是在以下领域有广泛应用：

- **机器学习**：在机器学习模型训练后，Milvus可以用来存储和搜索模型生成的向量。
- **计算机视觉**：用于图像和视频分析中的向量搜索，如图像匹配、相似图像搜索等。
- **语音识别**：在语音识别系统中，Milvus可以用来检索与查询语音最相似的向量。
- **推荐系统**：在推荐系统中，Milvus可以用来找到用户可能感兴趣的商品或内容。
- **自然语言处理**：Milvus可以用来检索与查询文本最相关的文档或句子。

此外，Milvus还可以应用于音频相似性搜索、分子相似性搜索等多个领域，为这些领域的数据处理和分析提供强大的支持。

综上所述，Milvus作为一款开源的向量数据库，以其高性能、高可用、高可靠和灵活性等特性，在机器学习、计算机视觉、语音识别等多个领域有着广泛的应用前景。
~~~

5.查询

召回几条、检测、优化

~~~
### 5.10 RAG存在问题

论⽂:《Seven Failure Points When Engineering a Retrieval Augmented
Generation System》
地址:https://arxiv.org/pdf/2401.05856
https://archive.is/bNbZo#selection-1643.0-1643.11
https://www.163.com/dy/article/JFTQNA200511D3QS.html

#### **5.10.1具体痛点问题总结**

- Index Process（⽂本向量化构建索引的过程）:
  MIssing Content(内容缺失): 原本的⽂本中就没有问题的答案
  ⽂档加载准确性和效率： ⽐如pdf⽂件的加载，如何提取其中的有⽤⽂字信息
  和图⽚信息等
  ⽂档切分的粒度： ⽂本切分的⼤⼩和位置会影响后⾯检索出来的上下⽂完整性
  和与⼤模型交互的token数量，怎么控制好⽂档切分的度，是个难题。

- Query Process（检索增强回答的过程中）:

  Missed Top Ranked: 错过排名靠前的⽂档
  Not in Context: 提取上下⽂与答案⽆关
  Wrong Format(格式错误): 例如需要Json，给了字符串
  Incomplete(答案不完整): 答案只回答了问题的⼀部分
  Not Extracted(未提取到答案:) 提取的上下⽂中有答案，但⼤模型没有提取出
  来
  Incorrect Specificity: 答案不够具体或过于具体

#### **5.10.2 痛点问题策略分析**

1、⽂档加载准确性和效率
**优化⽂档读取器** ⼀般知识库中的⽂档格式都不尽相同，HTML、PDF、
MarkDown、TXT、CSV等。每种格式⽂档都有其都有的数据组织⽅式。怎么
在读取这些数据时将⼲扰项去除（如⼀些特殊符号等），同时还保留原⽂本之
间的关联关系（如csv⽂件保留其原有的表格结构），是主要的优化⽅向。 ⽬
前针对这⽅⾯的探索为：针对每⼀类⽂档，涉及⼀个专⻔的读取器。如
LangChain中提供的WebBaseLoader专⻔⽤来加载HTML⽂本等。 ⽹
址:https://python.langchain.com/v0.1/docs/modules/data_connection/do
cument_loaders/

**数据清洗与增强** 输⼊垃圾，那也必定输出垃圾。如果你的源数据质量低劣，
⽐如包含互相冲突的信息，那不管你的 RAG ⼯作构建得多么好，它都不可能
⽤你输⼊的垃圾神奇地输出⾼质量结果。这个解决⽅案不仅适⽤于这个痛点，
任何RAG⼯作流程想要获得优良表现，都必须先清洁数据。

2、⽂档切分的粒度
粒度太⼤可能导致检索到的⽂本包含太多不相关的信息，降低检索准确性，粒
度太⼩可能导致信息不全⾯，导致答案的⽚⾯性。问题的答案可能跨越两个甚⾄多
个⽚段

**固定⻓度的分块：**直接设定块中的字数，每个⽂本块有多少字。
**内容重叠分块：**在固定⼤⼩分块的基础上，为了保持⽂本块之间语义上下⽂的
连贯性，在分块时，保持⽂本块之间有⼀定的内容重叠。
**基于结构的分块：**基于结构的分块⽅法利⽤⽂档的固有结构，如HTML或
Markdown中的标题和段落，以保持内容的逻辑性和完整性。
**基于递归的分块：**重复的利⽤分块规则不断细分⽂本块。在langchain中会先通
过段落换⾏符（\n\n）进⾏分割。然后，检查这些块的⼤⼩。如果⼤⼩不超过
⼀定阈值，则该块被保留。对于⼤⼩超过标准的块，使⽤单换⾏符（\n）再次
分割。以此类推，不断根据块⼤⼩更新更⼩的分块规则（如空格，句号）。
**分块⼤⼩的选择：**
不同的嵌⼊模型有其最佳输⼊⼤⼩。⽐如Openai的text-embedding-ada-
002的模型在256 或 512⼤⼩的块上效果更好。
⽂档的类型和⽤户查询的⻓度及复杂性也是决定分块⼤⼩的重要因素。处理
⻓篇⽂章或书籍时，较⼤的分块有助于保留更多的上下⽂和主题连贯性；⽽
对于社交媒体帖⼦，较⼩的分块可能更适合捕捉每个帖⼦的精确语义。如果
⽤户的查询通常是简短和具体的，较⼩的分块可能更为合适；相反，如果查
询较为复杂，可能需要更⼤的分块。

3、内容缺失
准备的外挂⽂本中没有回答问题所需的知识。这时候，RAG可能会提供⼀个⾃
⼰编造的答案。
**增加相应知识库：**将相应的知识⽂本加⼊到向量知识库中。
**数据清洗与增强：**输⼊垃圾，那也必定输出垃圾。如果你的源数据质量低劣，
⽐如包含互相冲突的信息，那不管你的 RAG ⼯作构建得多么好，它都不可能
⽤你输⼊的垃圾神奇地输出⾼质量结果。这个解决⽅案不仅适⽤于这个痛点，
任何RAG⼯作流程想要获得优良表现，都必须先清洁数据。
**更好的Prompt设计：**通过Prompts，让⼤模型在找不到答案的情况下，输
出“根据当前知识库，⽆法回答该问题”等提示。这样的提示，就能⿎励模型承
认⾃⼰的局限，并更透明地向⽤户传达它的不确定。虽然不能保证 100% 准确
度，但在清洁数据之后，精⼼设计 prompt 是最好的做法之⼀。

4、错过排名靠前的⽂档
外挂知识库中存在回答问题所需的知识，但是可能这个知识块与问题的向量相
似度排名并不是靠前的，导致⽆法召回该知识块传给⼤模型，导致⼤模型始终⽆法
得到正确的答案
**增加召回数量：**增加召回的 topK 数量，也就是说，例如原来召回前3个知识
块，修改为召回前5个知识块。不推荐此种⽅法，因为知识块多了，不光会增加

token消耗，也会增加⼤模型回答问题的⼲扰。
**重排（Reranking）：**该⽅法的步骤是，⾸先检索出 topN 个知识块（N > K，
过召回），然后再对这 topN 个知识块进⾏重排序，取重排序后的 K 个知识块
当作上下⽂。重排是利⽤另⼀个排序模型或排序策略，对知识块和问题之间进
⾏关系计算与排序。

5、提取上下⽂与答案⽆关
内容缺失或 错过排名靠前的⽂档的具体体现
~~~



#### 1.rag应用

（1）用requests模块获取https://movie.douban.com/信息

（2）BeautifulSoup，xpath解析，电影名称、url

（3）写入json文件 

  （4）读取文件、向量化、存储

（5）搜索

~~~python
from bs4 import BeautifulSoup
import  requests,os,json
res = requests.get('https://movie.douban.com/',headers={"User-Agent":"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0.0.0 Safari/537.36"})
html = res.text
soup = BeautifulSoup(html, 'html.parser')

movies = []

for review in soup.find_all('div', class_='review'):
    movie_link_tag = review.find('div', class_='review-hd').find('a')
    movie_title_tag = review.find('div', class_='review-meta').find_all('a')[-1]
    
    movie_url = movie_link_tag['href']
    movie_name = movie_title_tag.text.strip().replace('《', '').replace('》', '')
    
    movies.append({'电影名称': movie_name, 'url': movie_url})
    
# 指定文件名
file_name = 'movie.json'

# 使用 with 语句确保文件正确关闭
with open(os.path.join(file_name), 'w', encoding='utf-8') as file:
    # 使用 json.dump 将 Python 对象转换为 JSON 格式并写入文件
    json.dump(movies, file, ensure_ascii=False, indent=4)

print(f"数据已成功写入 {file_name} 文件")

# data = getdoc(file_name)
# print(data)
# 导入所需的模块和类
from langchain.embeddings import CacheBackedEmbeddings
from langchain.storage import LocalFileStore
from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import FAISS
from langchain.embeddings.dashscope import DashScopeEmbeddings

from langchain_text_splitters import CharacterTextSplitter

# 实例化向量嵌入器
embeddings = DashScopeEmbeddings()

# 初始化缓存存储器
store = LocalFileStore("./cache/")

# 创建缓存支持的嵌入器
cached_embedder = CacheBackedEmbeddings.from_bytes_store( embeddings, store, namespace=embeddings.model)

# 加载文档并将其拆分成片段
doc = TextLoader(file_name,encoding='utf-8').load()
spliter = CharacterTextSplitter("\n",chunk_size=200, chunk_overlap=0)
chunks = spliter.split_documents(doc)
 # 创建向量存储
faissdb = FAISS.from_documents(chunks, cached_embedder)
#以索引的方式保存
faissdb.save_local('movielist')



# 1导入prompt的类
from langchain.prompts import PromptTemplate
# 导入通义大模型
from langchain_community.llms import Tongyi

ask = "电影"
db = FAISS.load_local('movielist',cached_embedder,allow_dangerous_deserialization=True)
res = db.similarity_search(ask, k=3)

prompt = "请帮我从以下{res}中返回三部电影的名称和请求地址,返回格式转成json格式返回,返回格式转成json格式返回,只返回json数据，不要任务描述信息"
promptTemplate = PromptTemplate.from_template(prompt)
# 生成prompt
prompt = promptTemplate.format(res=res)
tongyi = Tongyi()
ret = tongyi.invoke(prompt)
data = json.loads(ret)
print(data)
~~~

#### 2.faiss封装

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
    
faissdb = DB()


from bs4 import BeautifulSoup
import  requests,os,json
res = requests.get('https://movie.douban.com/',headers={"User-Agent":"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0.0.0 Safari/537.36"})
html = res.text
soup = BeautifulSoup(html, 'html.parser')

movies = []

for review in soup.find_all('div', class_='review'):
    movie_link_tag = review.find('div', class_='review-hd').find('a')
    movie_title_tag = review.find('div', class_='review-meta').find_all('a')[-1]
    
    movie_url = movie_link_tag['href']
    movie_name = movie_title_tag.text.strip().replace('《', '').replace('》', '')
    
    movies.append({'电影名称': movie_name, 'url': movie_url})
    
# 指定文件名
file_name = 'movie.json'

# 使用 with 语句确保文件正确关闭
with open(os.path.join(file_name), 'w', encoding='utf-8') as file:
    # 使用 json.dump 将 Python 对象转换为 JSON 格式并写入文件
    json.dump(movies, file, ensure_ascii=False, indent=4)

print(f"数据已成功写入 {file_name} 文件")

# data = getdoc(file_name)
# print(data)
# 导入所需的模块和类
from langchain.embeddings import CacheBackedEmbeddings
from langchain.storage import LocalFileStore
from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import FAISS
from langchain.embeddings.dashscope import DashScopeEmbeddings

from langchain_text_splitters import CharacterTextSplitter

# 实例化向量嵌入器
embeddings = DashScopeEmbeddings()

# 初始化缓存存储器
store = LocalFileStore("./cache/")

# 创建缓存支持的嵌入器
cached_embedder = CacheBackedEmbeddings.from_bytes_store( embeddings, store, namespace=embeddings.model)

# 加载文档并将其拆分成片段
doc = TextLoader(file_name,encoding='utf-8').load()
spliter = CharacterTextSplitter("\n",chunk_size=200, chunk_overlap=0)
chunks = spliter.split_documents(doc)
# 创建向量存储
# faissdb = FAISS.from_documents(chunks, cached_embedder)
faissdb.add(chunks,'movielist')


# 1导入prompt的类
from langchain.prompts import PromptTemplate
# 导入通义大模型
from langchain_community.llms import Tongyi

ask = "电影"
res = faissdb.search(ask,'movielist',4)

prompt = "请帮我从以下{res}中返回三部电影的名称和请求地址,返回格式转成json格式返回,返回格式转成json格式返回,只返回json数据，不要任务描述信息"
promptTemplate = PromptTemplate.from_template(prompt)
# 生成prompt
prompt = promptTemplate.format(res=res)
tongyi = Tongyi()
ret = tongyi.invoke(prompt)
data = json.loads(ret)
print(data)
~~~

5.agent工作流编排

~~~
智能体
工作流编排

语义判断-》执行


电商平台-》首页
输入框-》查询，如果用户输入的订单号，查询mysql表中订单状态
             如果用户帮我推荐商品，查询用户近期购买过的商品类别，从faiss中获取同类商品推荐
             如果用户想查询物流，顺风接口中查询返回结果
             如果用户查查询天气，查询天气预报接口返回结果
~~~



天气预报接口：https://www.juhe.cn/docs/api/id/73

~~~python
from langchain.agents import initialize_agent,Tool
from langchain_community.llms import Tongyi
from langchain.agents import AgentType
llm = Tongyi()

#查询关于订单的问题
def search_order(input:str)->str:
    print("订单号为:",input)
    #查询mysql数据库 requests.get(url,params={"weather":input})
    orders = Orders.objects.filter(order_no=input).first()
    olist={"1":"生成","2":"已支付","3":"已发货"}
    status = olist[orders.status]
    time = orders.update_time
    return "订单状态："+status+"，发货日期:"+time


#查询关于推荐产品
def recommend_product(input:str)->str:
    #查询mysql数据库
    #查询用户近期购买过的商品类别，从faiss中获取同类商品推荐
    return "裙子"

#模拟问电商faq
def faq(input:str)->str:
    #查询faiss
    
    
    return "7天无理由退货"

  #模拟问电商faq
def weather(input:str)->str:
    import requests

    # 1213-根据城市查询天气 - 代码参考（根据实际业务情况修改）

    # 基本参数配置
    apiUrl = 'http://apis.juhe.cn/simpleWeather/query'  # 接口请求URL
    apiKey = '您申请的调用APIkey'  # 在个人中心->我的数据,接口名称上方查看

    # 接口请求入参配置
    requestParams = {
        'key': apiKey,
        'city': input,
    }

    # 发起接口网络请求
    response = requests.get(apiUrl, params=requestParams)

    # 解析响应结果
    if response.status_code == 200:
        responseResult = response.json()
        # 网络请求成功。可依据业务逻辑和接口文档说明自行处理。
        print(responseResult)
    else:
        # 网络异常等因素，解析结果异常。可依据业务逻辑自行处理。
        print('请求异常')
    
    
    return "7天无理由退货"


tools=[
    Tool(name="订单查询",func=search_order,
    description = "当用户咨询关于订单的问题用这个工具回答"),
    Tool(name="商品推荐",func=recommend_product,
    description = "当用户咨询关于推荐产品问题用这个工具回答"),
    Tool(name="物流",func=faq,
    description = "当用户咨询模物流问题这个工具回答"),
    Tool(name="天气预报",func=weather,
    description = "当用户咨询天气用这个工具回答"),
]
agent = initialize_agent(tools,llm,agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,verbose=True)
ask=request.GET.get('ask')
res = agent.invoke(ask)
print(res)
~~~

作业：

1.运行在线教育平台，网上找一个没加反爬网站

2.bs4,xpath解析 课程名称、图片、地址、价格

3.写入json文件

4.加载文件向量化

5.写一下页面查询，返回结果

