# 第五单元  RAG

## **一、昨日知识点回顾**

```python
1.langchain概述及应用场景
2.prompt提示词的应用
```

------

## **二、考核目标**

```
1.示例选择器的类型
2.prompts和示例选择器综合案例应用
3.输出解析器的各种类型及应用
```

------

## **三、本单元知识详讲**

### 5.1 rag系统

#### 5.1.1 RAG(Retrieval Augmented Generation)-检索增强⽣成LLM的局限性 

将⼤模型应⽤于实际业务场景时会发现，通⽤的基础⼤模型基本⽆法满⾜我们的实 

际业务需求，主要有以下⼏⽅⾯原因 

LLM的知识不是实时的，不具备知识更新 

LLM可能不知道你私有的领域/业务知识 

LLM有时会在回答中⽣成看似合理但实际上是错误的信息

#### 5.1.2为什么会⽤到RAG 

1、提⾼准确性: 通过检索相关的信息，RAG可以提⾼⽣成⽂本的准确性。 

2、减少训练成本：与需要⼤量数据来训练的⼤型⽣成模型相⽐，RAG可以通过检 

索机制来减少所需的训练数据量，从⽽降低训练成本。 

3、适应性强：RAG模型可以适应新的或不断变化的数据。由于它们能够检索最新 

的信息，因此在新数据和事件出现时，它们能够快速适应并⽣成相关的⽂本。 5.1.3根据长度选择

#### 5.1.3 RAG vs Fine-tuning 

RAG（检索增强⽣成）是把内部的⽂档数据先进⾏embedding，借助检索先获得⼤ 

致的知识范围答案，再结合prompt给到LLM，让LLM⽣成最终的答案 

Fine-tuning（微调）是⽤⼀定量的数据集对LLM进⾏局部参数的调整，以期望

LLM更加理解我们的业务逻辑，有更好的zero-shot能⼒

#### 5.1.4RAG概念

RAG（Retrieval Augmented Generation）顾名思义，通过检索外部数据，增强⼤ 

模型的⽣成效果。 

RAG即检索增强⽣成，为LLM提供了从某些数据源检索到的信息，并基于此修正⽣ 

成的答案。RAG 基本上是Search + LLM 提示，可以通过⼤模型回答查询，并将 

搜索算法所找到的信息作为⼤模型的上下⽂。查询和检索到的上下⽂都会被注⼊到 

发送到 LLM 的提示语中。 

#### 5.1.5 RAG系统⼯作流程图解

![image-20250321152056960](/Users/hanxiaobai/Library/Application Support/typora-user-images/image-20250321152056960.png)

![image-20250321152133441](/Users/hanxiaobai/Library/Application Support/typora-user-images/image-20250321152133441.png)

索引（Indexing）：索引⾸先清理和提取各种格式的原始数据，如 PDF、 

HTML、 Word 和 Markdown，然后将其转换为统⼀的纯⽂本格式。为了适应语⾔ 

模型的上下⽂限制，⽂本被分割成更⼩的、可消化的块（chunk）。然后使⽤嵌⼊ 

模型将块编码成向量表示，并存储在向量数据库中。这⼀步对于在随后的检索阶段 

实现⾼效的相似性搜索⾄关重要。知识库分割成 chunks，并将 chunks 向量化⾄ 

向量库中 

检索（Retrieval）：在收到⽤户查询（Query）后，RAG 系统采⽤与索引阶段相同 

的编码模型将查询转换为向量表示，然后计算索引语料库中查询向量与块向量的相

似性得分。该系统优先级和检索最⾼ k （Top-K）块，显示最⼤的相似性查询。 

RAG系统的搭建流程这些块随后被⽤作 prompt 中的扩展上下⽂。Query 向量化，匹配向量空间中相近 

的 chunks 

RAG具体实现流程：加载⽂件 => 读取⽂本 => ⽂本分割 =>⽂本向量化 =>输⼊问 

题向量化 =>在⽂本向量中匹配出与问题向量最相似的 top k 个 =>匹配出的⽂本作 

为上下⽂和问题⼀起添加到 prompt 中 =>提交给 LLM ⽣成回答

![image-20250321152404635](/Users/hanxiaobai/Library/Application Support/typora-user-images/image-20250321152404635.png)

### 5.2向量化

#### 5.2.1向量与Embeddings的定义

在数学中，向量（也称为欧⼏⾥得向量、⼏何向量），指具有⼤⼩（magnitude） 

和⽅向的量。它可以形象化地表示为带箭头的线段。箭头所指：代表向量的⽅向； 

线段⻓度：代表向量的⼤⼩。

![image-20250321152815966](/Users/hanxiaobai/Library/Application Support/typora-user-images/image-20250321152815966.png)

![image-20250321152839812](/Users/hanxiaobai/Library/Application Support/typora-user-images/image-20250321152839812.png)

![image-20250321152852914](/Users/hanxiaobai/Library/Application Support/typora-user-images/image-20250321152852914.png)

![image-20250321161550576](/Users/hanxiaobai/Library/Application Support/typora-user-images/image-20250321161550576.png)

~~~python
from openai import OpenAI
from dotenv import load_dotenv
import numpy as np
from numpy import dot
from numpy.linalg import norm
load_dotenv()
import os
os.environ["http_proxy"] = "http://127.0.0.1:7897"
os.environ["https_proxy"] = "http://127.0.0.1:7897"
client = OpenAI()
def cos_sim(a, b):
 '''余弦距离 -- 越⼤越相似'''
 return dot(a, b)/(norm(a)*norm(b))
def l2(a, b):
 '''欧式距离 -- 越⼩越相似'''
 x = np.asarray(a)-np.asarray(b)
 return norm(x)
def get_embeddings(texts, model="text-embedding-3-large"):
 data = client.embeddings.create(input=texts, model=model).data
 # print(data)
 # 返回了⼀个包含所有嵌⼊表示的列表
 return [x.embedding for x in data]
~~~

#### 5.2.2文档的加载与切割

![image-20250321162041095](/Users/hanxiaobai/Library/Application Support/typora-user-images/image-20250321162041095.png)

把⽂本切分成chunks 

● 按照句⼦来切分

● 按照字符数来切分

● 按固定字符数 结合overlapping window 

● 递归⽅法 RecursiveCharacterTextSplitter 

按照句⼦来切分

~~~python
import re
text = "⾃然语⾔处理（NLP），作为计算机科学、⼈⼯智能与语⾔学的交融之地，致⼒于赋予计算 机解析和处理⼈类语⾔的能⼒。在这个领域，机器学习发挥着⾄关重要的作⽤。利⽤多样的算法，机 器得以分析、领会乃⾄创造我们所理解的语⾔。从机器翻译到情感分析，从⾃动摘要到实体识别，NLP的应⽤已遍布各个领域。随着深度学习技术的⻜速进步，NLP的精确度与效能均实现了巨⼤⻜跃。如 今，部分尖端的NLP系统甚⾄能够处理复杂的语⾔理解任务，如问答系统、语⾳识别和对话系统等。NLP的研究推进不仅优化了⼈机交流，也对提升机器的⾃主性和智能⽔平起到了关键作⽤。"
# 正则表达式匹配中⽂句⼦结束的标点符号
sentences = re.split(r'(。|？|！|\…\…)', text)
# 重新组合句⼦和结尾的标点符号
chunks = [sentence + (punctuation if punctuation else '') for sentence, pu
nctuation in zip(sentences[::2], sentences[1::2])]
for i, chunk in enumerate(chunks):
 print(f"块 {i+1}: {len(chunk)}: {chunk}")
~~~

按照固定字符数切分

~~~python
def split_by_fixed_char_count(text, count):
 return [text[i:i+count] for i in range(0, len(text), count)]
# 假设我们按照每100个字符来切分⽂本
chunks = split_by_fixed_char_count(text, 100)
for i, chunk in enumerate(chunks):
 print(f"块 {i+1}: {len(chunk)}: {chunk}")
~~~

按固定字符数 结合overlapping window

~~~python
def sliding_window_chunks(text, chunk_size, stride):
 return [text[i:i+chunk_size] for i in range(0, len(text), stride)]
chunks = sliding_window_chunks(text, 100, 50) # 100个字符的块，步⻓为50
for i, chunk in enumerate(chunks):
 print(f"块 {i+1}: {len(chunk)}: {chunk}") 123456
~~~

递归⽅法 RecursiveCharacterTextSplitter 

~~~python
from langchain.text_splitter import RecursiveCharacterTextSplitter
text = """
⾃然语⾔处理（NLP），作为计算机科学、⼈⼯智能与语⾔学的交融之地，致⼒于赋予计算机解析和 处理⼈类语⾔的能⼒。在这个领域，机器学习发挥着⾄关重要的作⽤。利⽤多样的算法，机器得以分 析、领会乃⾄创造我们所理解的语⾔。从机器翻译到情感分析，从⾃动摘要到实体识别，NLP的应⽤ 已遍布各个领域。随着深度学习技术的⻜速进步，NLP的精确度与效能均实现了巨⼤⻜跃。如今，部 分尖端的NLP系统甚⾄能够处理复杂的语⾔理解任务，如问答系统、语⾳识别和对话系统等。NLP的研
究推进不仅优化了⼈机交流，也对提升机器的⾃主性和智能⽔平起到了关键作⽤。
"""
splitter = RecursiveCharacterTextSplitter(
 chunk_size=50,
 chunk_overlap=10,
 length_function=len, )
chunks = splitter.split_text(text)
for i, chunk in enumerate(chunks):
 print(f"块 {i + 1}: {len(chunk)}: {chunk}")
~~~

### 5.3向量检索

#### 5.3.1向量检索的方式

1、关键字搜索：通过⽤户输⼊的关键字来查找⽂本数据。 

2、语义搜索：不仅考虑关键词的匹配，还考虑词汇之间的语义关系，以提供更准

确的搜索结果。

**关键词搜索案例**

~~~python
# 连接 Redis
r = redis.Redis(host='localhost', port=6379, decode_responses=True)
# 读取数据
with open('train_zh.json', 'r', encoding='utf-8') as f:
 data = [json.loads(line) for line in f]
# 取出问题和输出数据
instructions = [entry['instruction'] for entry in data[0:1000]]
outputs = [entry['output'] for entry in data[0:1000]]
# print("instructions", instructions)
# print("outputs", outputs)
# 将数据存储到 Redis
for instruction, output in zip(instructions, outputs):
 r.set(instruction, output) # 存⼊ Redis，值序列化为 JSON
# 搜索函数：根据关键字搜索 instruction 中包含该关键字的条⽬
def search_instructions(keyword, top_n=3):
 # 通过模糊匹配
 keys = r.keys(pattern="*" + keyword + "*")
 data = []
 for key in keys:
 data.append(r.get(key))
 return data[:top_n]
 
 result = search_instructions("⽩癜⻛")
~~~

#### 5.3.2向量数据库

在⼈⼯智能时代，向量数据库已成为数据管理和AI模型不可或缺的⼀部分。向量数据库是⼀种专⻔设计⽤来存储和查询向量嵌⼊数据的数据库。这些向量嵌⼊是AI模型⽤于识别模式、关联和潜在结构的关键数据表示。 

随着AI和机器学习应⽤的普及，这些模型⽣成的嵌⼊包含⼤量属性或特征，使得它们的表示难以管理。这就是为什么数据从业者需要⼀种专⻔为处理这种数据⽽开发的数据库，这就是向量数据库的⽤武之地 

**Milvus**

Milvus: milvus.io/ 

Milvus的关键特性包括： 

● 毫秒级搜索万亿级向量数据集 

● 简单管理⾮结构化数据

● 可靠的向量数据库，始终可⽤ 

● ⾼度可扩展和适应性强

● 混合搜索 

● 统⼀的Lambda结构 

● 受到社区⽀持，得到⾏业认可

**Chroma** 

Chroma: www.trychroma.com/ 

Chroma的关键特性包括: 

● 功能丰富：⽀持查询、过滤、密度估计等多种功能 

● 即将添加的语⾔链（LangChain）、LlamaIndex等更多功能 

● 相同的API可以在Python笔记本中运⾏，也可以扩展到集群，⽤于开发、测试 

和⽣产

**Faiss**

Faiss:https://github.com/facebookresearch/faiss 

Faiss的关键特性包括： 

● 不仅返回最近的邻居，还返回第⼆近、第三近和第k近的邻居 

● 可以同时搜索多个向量，⽽不仅仅是单个向量（批量处理） 

● 使⽤最⼤内积搜索⽽不是最⼩欧⼏⾥得搜索 

● 也⽀持其他距离度量，但程度较低。 

● 返回查询位置附近指定半径内的所有元素（范围搜索） 

● 可以将索引存储在磁盘上，⽽不仅仅是RAM中 

#### 5.3.3 如何选型向量数据库 

在选择适合项⽬的向量数据库时，需要根据项⽬的具体需求、团队的技术背景和资 

源情况来综合评估。以下是⼀些建议和注意事项： 

向量嵌⼊的⽣成 

● 如果已经有了⾃⼰的向量嵌⼊⽣成模型，那么需要的是⼀个能够⾼效存储和查询这些向量的数据库 

● 如果需要数据库服务来⽣成向量嵌⼊，那么应该选择提供这类功能的产品延迟要求 

● 对于需要实时响应的应⽤程序，低延迟是关键。需要选择能够提供快速查询响应的数据库 

● 如果应⽤程序允许批量处理，那么可以选择那些优化了⼤批量数据处理的数据库开发⼈员的经验 

● 根据团队的技术栈和经验，选择⼀个易于集成和使⽤的数据库 

● 如果团队成员对某些技术或框架更熟悉，那么选择⼀个能够与之⽆缝集成的数据库会更有利 

#### 5.3.4chromadb演示

安装模块

~~~
pip install chromadb
~~~

~~~python
from openai import OpenAI
import chromadb
from chromadb.config import Settings
from dotenv import load_dotenv
import json
load_dotenv()
import os

os.environ["http_proxy"] = "http://127.0.0.1:7897"
os.environ["https_proxy"] = "http://127.0.0.1:7897"

client = OpenAI()

def get_embeddings(texts, model="text-embedding-ada-002"):
    '''封装 OpenAI 的 Embedding 模型接口'''
    data = client.embeddings.create(input=texts, model=model).data
    return [x.embedding for x in data]

with open('train_zh.json', 'r', encoding='utf-8') as f:
    data = [json.loads(line) for line in f]

# print(data[0:100])
instructions = [entry['instruction'] for entry in data[0:1000]]
outputs = [entry['output'] for entry in data[0:1000]]

class MyVectorDBConnector:
    def __init__(self, collection_name, embedding_fn):
        chroma_client = chromadb.Client(Settings(allow_reset=True))
        # 为了演示，实际不需要每次 reset()
        chroma_client.reset()
        # 创建一个 collection
        self.collection = chroma_client.get_or_create_collection(name=collection_name)
        self.embedding_fn = embedding_fn

    def add_documents(self, instructions, outputs):
        '''向 collection 中添加文档与向量'''
        embeddings = self.embedding_fn(instructions)
        self.collection.add(
            embeddings=embeddings,  # 每个文档的向量
            documents=outputs,  # 文档的原文
            ids=[f"id{i}" for i in range(len(outputs))]  # 每个文档的 id
        )
        # print(self.collection.count())

    def search(self, query, top_n):
        '''检索向量数据库'''
        results = self.collection.query(
            query_embeddings=self.embedding_fn([query]),
            n_results=top_n
        )
        return results


# 创建一个向量数据库对象
vector_db = MyVectorDBConnector("demo", get_embeddings)
# 向向量数据库中添加文档
vector_db.add_documents(instructions, outputs)
# user_query = "白癜风"
user_query = "得了白癜风怎么办?"
results = vector_db.search(user_query, 2)
# print(results)
for para in results['documents'][0]:
    print(para + "\n")
~~~

**混合检索** 

混合搜索结合了两种检索信息的⽅法 

● 词法搜索 (BM25) ：这种传统⽅法根据精确的关键字匹配来检索⽂档。例如， 

如果您搜索“cat on the mat”，它将找到包含这些确切单词的⽂档。

● 基于嵌⼊的搜索（密集检索） ：这种较新的⽅法通过⽐较⽂档的语义来检索⽂ 

档。查询和⽂档都被转换为⾼维向量（嵌⼊），系统检索其含义（向量表示） 

最接近查询的⽂档。

通过结合这两种⽅法，混合搜索可以提供更好的结果。它利⽤基于关键字的 

BM25 的精度和密集检索的语义理解，确保系统根据所使⽤的单词及其含义找到最 

相关的⽂档。 

将 BM25 与上下⽂嵌⼊相结合的关键优势在于，它们各⾃的强项能够互补： 

\- BM25：擅⻓精确匹配关键词，适合特定术语⾄关重要的场景。 

\- 基于嵌⼊的检索：即使查询中没有确切关键词，也能够理解深层语义，捕捉意 

图。

这种组合让 RAG 系统能够检索到既包含正确关键词、⼜符合查询意图的⽂档，从 

⽽显著提升⽣成内容的质量。 

实现混合搜索，在此示例中，我们将使⽤rank_bm25库来实现词法搜索：



## **四、本单元知识总结**

```python
1.示例选择器的类型
2.prompts和示例选择器综合案例应用
3.输出解析器的各种类型及应用

```

