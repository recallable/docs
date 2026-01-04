![image-20251104101732844](images/image-20251104101732844.png)

### 1.需求分析

复杂病例辅助诊断：当医生面对罕见病或复杂病症时，RAG 技术可以快速检索全球范围内的最新临床指南、权威研究文献以及相似病例的诊疗经验等信息。例如，对于患有罕见的多囊肾病的患者，RAG 能依据其症状、检查结果等，即时调取如 KDIGO 2023 等相关指南，为医生提供全面的诊断思路和治疗建议，帮助医生制定更精准的个体化治疗方案。

### 2.rag实现流程

| 阶段         | 步骤                       | 核心作用                                                     | 常见方法 / 工具                                              |
| ------------ | -------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ |
| **离线阶段** | 1. 原始数据采集            | 收集 LLM 所需的外部知识（解决 “知识来源” 问题）              | - 结构化数据：数据库（MySQL、MongoDB）、Excel - 非结构化数据：PDF、文档、网页、论文 - 半结构化数据：JSON、XML |
|              | 2. 数据清洗与预处理        | 去除无用信息，统一格式，提升后续检索精度                     | - 去重：删除重复文档 - 去噪：剔除广告、页眉页脚、乱码 - 格式统一：将 PDF 转为纯文本、图片 OCR 提取文字 |
|              | 3. 文档拆分（Chunking）    | 解决 “长文档无法直接向量化” 问题，确保每个片段（Chunk）语义完整 | - 按字数拆分：固定长度（如 500 字）+ 重叠（如 50 字，避免断句） - 按语义拆分：基于段落、章节、句子边界（如用 LangChain 的 RecursiveCharacterTextSplitter） |
|              | 4. 文本向量化（Embedding） | 将文本转为计算机可计算的 “向量”，用向量距离衡量语义相似度    | - 模型：OpenAI Embedding（text-embedding-3-small）、开源模型（BERT、Sentence-BERT） - 原理：语义越近的文本，向量距离（余弦距离）越小 |
|              | 5. 向量存储（Vector DB）   | 高效存储 / 检索向量（比传统数据库快 10-100 倍）              | - 常用工具：Pinecone、Chroma、Milvus、FAISS（轻量开源） - 核心能力：支持 “近似最近邻检索（ANN）”，快速找到与问题向量相似的 Chunk |
|              | 6. 知识库维护              | 确保知识库时效性、准确性，避免 “用旧知识回答新问题”          | - 定期更新：新增最新文档（如 2024 年行业报告）、删除过期信息（如旧政策） - 去重优化：合并重复或高度相似的 Chunk |
| **在线阶段** | 7. 用户问题预处理          | 优化问题表达，减少歧义，提升检索准确性                       | - 纠错：修正错别字（如 “RAG 流成图”→“RAG 流程图”） - 改写：将模糊问题明确化（如 “怎么用 RAG？”→“如何搭建基础 RAG 的知识库和检索流程？”） |
|              | 8. 问题向量化              | 与 “文档向量化” 用**同一模型**，确保向量空间一致（否则无法比较相似度） | - 同步骤 4 的 Embedding 模型（如用 Sentence-BERT 处理文档，就必须用它处理问题） |
|              | 9. 向量检索（Top-K）       | 从向量库中找到与问题最相关的 K 个 Chunk（K 通常取 3-10，过多会增加 LLM 负担） | - 检索策略：余弦距离、欧氏距离排序 - 优化：结合元数据过滤（如限定 “2023 年后的文档”） |
|              | 10. 检索结果过滤           | 去除低相关性、重复的 Chunk，避免干扰 LLM 生成                | - 相关性阈值：过滤向量距离超过阈值的 Chunk（如余弦距离 < 0.7 的剔除） - 去重：合并内容重复的检索结果 |
|              | 11. Prompt 构建            | 将 “问题 + 检索知识” 组织成 LLM 能理解的格式，引导其基于知识回答 | - 模板示例： “基于以下知识回答问题： {检索到的 Chunk1} {检索到的 Chunk2} 问题：{用户问题} 要求：只基于上述知识，不编造内容。” |
|              | 12. LLM 生成回答           | 核心环节：LLM 结合检索到的知识生成准确回答，避免幻觉         | - 常用 LLM：GPT-4、Claude 3、开源模型（Llama 3、Qwen） - 关键：通过 Prompt 约束 LLM “只使用提供的知识”，不依赖内部旧知识 |
|              | 13. 结果优化               | 进一步提升回答的准确性、可读性                               | - 事实校验：用小模型或规则检查回答是否与检索知识一致 - 格式调整：按用户需求输出（如列表、表格、Markdown） |
|              | 14. 输出最终回答           | 向用户返回清晰、准确的结果，部分场景可附带 “引用来源”（增强可信度） | - 示例：“回答：XXX 参考知识来源：文档《RAG 技术白皮书 2024》P15、网页 https://xxx” |

### 3.具体实现

#### 1.数据收集

业务获取：数据库（MySQL、MongoDB）

非结构化数据：PDF、文档、网页、论文 、excel

网络爬取：requests+threading+bs4/xpath

模型蒸馏：prompt提示词生成

##### 1.1 数据爬取 

多线程爬取的工作原理基于传统的网络爬虫，但通过多线程技术，能够同时发起多个HTTP请求，从而提高爬取效率。具体步骤如下：

1. **初始化**：定义起始URL和爬取规则。
2. **任务队列**：将待爬取的URL存放在队列中。
3. **多线程处理**：创建多个线程从队列中取出URL并发起HTTP请求。
4. **内容解析**：对获取的网页内容进行解析，提取有用信息和新的URL。
5. **结果存储**：将解析结果存储到数据库或文件中。
6. **重复过程**：继续从队列中获取URL，直到队列为空。

多线程爬取的优势

1. **提高效率**：多线程可以充分利用计算机的多核心优势，同时处理多个任务，从而显著提高数据抓取的效率。
2. **资源利用**：在多线程环境下，即使某个线程在等待服务器响应时，其他线程仍然可以继续执行，从而提高了资源的利用率。
3. **降低延迟**：通过并发请求，可以减少单个请求的等待时间，从而降低整体延迟。

安装库

~~~
pip install requests beautifulsoup4
~~~

代码实现

~~~python
import requests  
from bs4 import BeautifulSoup  
from threading import Thread, Lock  
import time  
lock = Lock() 
  
# 豆瓣电影TOP250的基础URL  
BASE_URL = 'https://movie.douban.com/top250'  
# https://movie.douban.com/top250?start=0&filter=
HEADERS = {  
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'}  
movies =[]

def fetch_page(url):  
    print(url)
    response = requests.get(url, headers=HEADERS, timeout=10)  
    html_content=response.text
    soup = BeautifulSoup(html_content, 'html.parser')  

    # 提取电影信息  
    movie_list = soup.find_all('div', class_='item')  
    for movie in movie_list:  
        rank = movie.find('em').text  
        title = movie.find('span', class_='title').text  
        rating = movie.find('span', class_='rating_num').text  
        link = movie.find('a')['href']  
            
        with lock:  
            movies.append({  
                'rank': rank,  
                'title': title,  
                'rating': rating,  
                'link': link  
            }) 
threads = []         
        
for i in range(10):
    url = BASE_URL + '?start=' + str(i * 25)
    t = Thread(target=fetch_page, args=(url,)) 
    threads.append(t)  
    t.start()
    
   
for thread in threads:  
    thread.join() 
    
# print(movies)


~~~

### 实现流程

1.读取pdf文档

2.切割

3.向量化

4.存储

5.搜索

### 基础实现

~~~python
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

from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter

# 加载PDF
loader = PyPDFLoader("./常见慢性疾病.pdf")
pages = loader.load()  # 不立即拆分，先加载所有页

# 定义文本拆分器（按字符长度拆分）
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,  # 每个片段的字符数
    chunk_overlap=200,  # 片段间重叠字符数（保持上下文）
    separators=["\n\n", "\n", ". ", " ", ""]  # 拆分分隔符优先级
)

# 拆分所有页面内容
chunks = text_splitter.split_documents(pages)


 # 创建向量存储
db = FAISS.from_documents(chunks, cached_embedder)
#以索引的方式保存
key = 'doctors'
db.save_local(key)

db = FAISS.load_local("doctors",cached_embedder,allow_dangerous_deserialization=True)
res = db.similarity_search("⾼⾎压性肾损害CT 影像表现有哪些?", k=1)
for i in res:
    print(i.page_content)
~~~

![image-20250829120650963](images/image-20250829120650963.png)

6.f1值评估

~~~python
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

from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter

# 加载PDF
loader = PyPDFLoader("./常见慢性疾病.pdf")
pages = loader.load()  # 不立即拆分，先加载所有页

# 定义文本拆分器（按字符长度拆分）
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,  # 每个片段的字符数
    chunk_overlap=200,  # 片段间重叠字符数（保持上下文）
    separators=["\n\n", "\n", ". ", " ", ""]  # 拆分分隔符优先级
)

# 拆分所有页面内容
chunks = text_splitter.split_documents(pages)


 # 创建向量存储
db = FAISS.from_documents(chunks, cached_embedder)
#以索引的方式保存
key = 'doctors'
db.save_local(key)

db = FAISS.load_local("doctors",cached_embedder,allow_dangerous_deserialization=True)
res = db.similarity_search("⾼⾎压性肾损害CT 影像表现有哪些?", k=1)
list1=[]

list2=["• 早期（肾功能代偿期）CT 平扫⽆明显异常，增强 CT 可⻅肾动脉分⽀细⼩；• 中期（肾功能失代偿期）双肾体积缩⼩（⻓径 < 9cm，正常成⼈ 10-12cm），肾实质密度均匀降低，⽪髓质分界模糊；• 晚期（尿毒症期）双肾明显萎缩，表⾯凹凸不平，肾实质变薄（<1cm），伴肾周脂肪间隙增宽。"]

for i in res:
    list1.append(i.page_content)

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
calculate_f1(list1,list1)
calculate_f1(list1,list2)


~~~

![image-20250829121947623](images/image-20250829121947623.png)

### 调整评估方法

~~~python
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

from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter

# 加载PDF
loader = PyPDFLoader("./常见慢性疾病.pdf")
pages = loader.load()  # 不立即拆分，先加载所有页

# 定义文本拆分器（按字符长度拆分）
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,  # 每个片段的字符数
    chunk_overlap=200,  # 片段间重叠字符数（保持上下文）
    separators=["\n\n", "\n", ". ", " ", ""]  # 拆分分隔符优先级
)

# 拆分所有页面内容
chunks = text_splitter.split_documents(pages)


 # 创建向量存储
db = FAISS.from_documents(chunks, cached_embedder)
#以索引的方式保存
key = 'doctors'
db.save_local(key)

db = FAISS.load_local("doctors",cached_embedder,allow_dangerous_deserialization=True)
res = db.similarity_search_with_score("⾼⾎压性肾损害CT 影像表现有哪些?", k=3)
# list1=[]
# list2=["• 早期（肾功能代偿期）CT 平扫⽆明显异常，增强 CT 可⻅肾动脉分⽀细⼩；• 中期（肾功能失代偿期）双肾体积缩⼩（⻓径 < 9cm，正常成⼈ 10-12cm），肾实质密度均匀降低，⽪髓质分界模糊；• 晚期（尿毒症期）双肾明显萎缩，表⾯凹凸不平，肾实质变薄（<1cm），伴肾周脂肪间隙增宽。"]

# for i in res:
#     list1.append(i.page_content)

from sklearn.metrics import precision_score, recall_score, f1_score

def calculate_rag_f1(predictions: list[str], ground_truths: list[str]) -> dict:
    """
    修复F1计算逻辑：
    - 原sklearn方法不适用于文本片段匹配，改用“关键词匹配+完整度计算”
    - 更符合RAG场景的评估逻辑
    """
    # 步骤1：提取Ground Truth的核心关键词（基于您的标准答案，手动筛选关键特征）
    gt_keywords = [
        "早期（肾功能代偿期）",
        # "肾功能代偿期、CT 平扫无明显异常、增强 CT、肾动脉分支细小",
        "中期（肾功能失代偿期）",
        # "肾功能失代偿期、双肾体积缩小、长径 < 9cm、正常成人 10-12cm、肾实质密度均匀降低、皮髓质分界模糊"
        "晚期（尿毒症期）双肾明显萎缩"
    ]
    
    # 步骤2：计算每个预测结果的关键词命中数
    hit_details = []
    for pred in predictions:
        hit_count = sum(1 for keyword in gt_keywords if keyword in pred)
        hit_rate = hit_count / len(gt_keywords)  # 该预测的关键词命中率
        hit_details.append({"pred": pred, "hit_count": hit_count, "hit_rate": hit_rate})
    
    # 步骤3：计算精确率（Precision）：有效预测数/总预测数（有效=命中率≥50%）
    valid_preds = [d for d in hit_details if d["hit_rate"] >= 0.5]
    precision = len(valid_preds) / len(predictions) if predictions else 0.0
    
    # 步骤4：计算召回率（Recall）：总命中关键词数/总关键词数
    total_hit_keywords = sum(d["hit_count"] for d in hit_details)
    recall = total_hit_keywords / len(gt_keywords) if gt_keywords else 0.0
    
    # 步骤5：计算F1分数
    f1 = 2 * (precision * recall) / (precision + recall) if (precision + recall) else 0.0
    
    # 输出详细评估日志
    print("\n=== F1评估详细结果 ===")
    print(f"Ground Truth关键词总数：{len(gt_keywords)}")
    print(f"预测结果总数：{len(predictions)}，有效预测数（命中率≥50%）：{len(valid_preds)}")
    print(f"总命中关键词数：{total_hit_keywords}")
    print(f"精确率：{precision:.4f} | 召回率：{recall:.4f} | F1值：{f1:.4f}")
    # for i, detail in enumerate(hit_details):
    #     print(f"\n预测结果{i+1}（命中率：{detail['hit_rate']:.2%}）：")
    #     print(f"内容：{detail['pred'][:200]}...")
    
    return {"f1": f1, "precision": precision, "recall": recall}

predictions = [doc.page_content for doc, _ in res]
ground_truths = [
        "• 早期（肾功能代偿期）CT 平扫无明显异常，增强 CT 可见肾动脉分支细小；• 中期（肾功能失代偿期）双肾体积缩小（长径 < 9cm，正常成人 10-12cm），肾实质密度均匀降低，皮髓质分界模糊；• 晚期（尿毒症期）双肾明显萎缩，表面凹凸不平，肾实质变薄（<1cm），伴肾周脂肪间隙增宽。"
    ]
    
# 4. 执行F1评估
calculate_rag_f1(predictions=predictions, ground_truths=ground_truths)



~~~

![image-20250829151950673](images/image-20250829151950673.png)



7.优化评估

~~~python
# 导入所需的模块和类
from langchain.embeddings import CacheBackedEmbeddings
from langchain.storage import LocalFileStore
from langchain_community.vectorstores import FAISS
from langchain.embeddings.dashscope import DashScopeEmbeddings
# 改用更优的PDF加载器（替换PyPDFLoader）
from langchain_community.document_loaders import PyPDFium2Loader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.schema import Document
import re  # 用于文本清洗

# --------------------------
# 1. 优化1：PDF加载（精准提取+元数据保留）
# --------------------------
def load_pdf_with_clean_text(pdf_path: str) -> list[Document]:
    """
    优化PDF加载：
    - 使用PyPDFium2Loader精准提取文本（支持中文/复杂格式）
    - 清洗文本（去多余空格、换行，统一格式）
    - 保留页码元数据（便于后续验证）
    """
    if not pdf_path.endswith(".pdf"):
        raise ValueError("请传入合法的PDF文件路径")
    
    # 初始化加载器（按页加载，保留页码元数据）
    loader = PyPDFium2Loader(pdf_path)
    pages = loader.load()  # 每个Document含page_content和metadata（page页码，从0开始）
    
    # 文本清洗：去除多余空格、连续换行，统一格式
    cleaned_pages = []
    for page in pages:
        # 清洗规则：1. 多空格→单空格；2. 连续换行→单换行；3. 去除首尾空白
        clean_content = re.sub(r"\s+", " ", page.page_content.strip())  # 多空格→单空格
        clean_content = re.sub(r"\n+", "\n", clean_content)  # 连续换行→单换行
        
        # 重新构造Document，保留清洗后的文本和元数据
        cleaned_doc = Document(
            page_content=clean_content,
            metadata={
                "page": page.metadata.get("page", 0) + 1,  # 页码从1开始（符合用户习惯）
                "source": pdf_path
            }
        )
        cleaned_pages.append(cleaned_doc)
    
    print(f"PDF加载完成：共{len(cleaned_pages)}页，文本已清洗")
    return cleaned_pages

# --------------------------
# 2. 优化2：文本分片（精准拆分+片段完整性保障）
# --------------------------
def split_text_with_integrity(documents: list[Document]) -> list[Document]:
    """
    优化分片逻辑：
    - 缩小chunk_size（500字符），减少单片段无关内容
    - 优先按段落分隔符拆分（确保标准答案不被拆分）
    - 保留元数据（页码），便于后续定位
    """
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,  # 核心优化：从1000→500，避免片段过长
        chunk_overlap=50,  # 重叠50字符（平衡上下文和完整性）
        # 分隔符优先级：优先按段落（\n\n）、项目符号（•）、句号拆分，最后按空格
        separators=["\n\n", "• ", ". ", "。 ", " ", ""],
        length_function=len  # 按中文字符数计算（符合中文文本特点）
    )
    
    # 分片并继承元数据（每个片段保留原页面的页码）
    split_chunks = text_splitter.split_documents(documents)
    
    # 过滤空片段（避免无效数据）
    valid_chunks = [chunk for chunk in split_chunks if chunk.page_content.strip()]
    
    print(f"文本分片完成：共{len(valid_chunks)}个有效片段")
    # 打印前2个片段示例（验证拆分效果）
    for i, chunk in enumerate(valid_chunks[:2]):
        print(f"\n片段{i+1}（页码：{chunk.metadata['page']}）：")
        print(chunk.page_content[:200] + "...")  # 显示前200字符
    return valid_chunks

# --------------------------
# 3. 初始化嵌入器与向量库
# --------------------------
# 实例化向量嵌入器（带缓存，避免重复计算）
embeddings = DashScopeEmbeddings(model="text-embedding-v2")  # 指定模型，确保稳定性
store = LocalFileStore("./cache/")
cached_embedder = CacheBackedEmbeddings.from_bytes_store(
    embeddings, store, namespace=embeddings.model
)

# 加载PDF（优化后逻辑）
pdf_path = "./常见慢性疾病.pdf"
cleaned_pages = load_pdf_with_clean_text(pdf_path)

# 文本分片（优化后逻辑）
valid_chunks = split_text_with_integrity(cleaned_pages)

# 构建/加载向量库（复用原逻辑，确保兼容性）
key = 'doctors_optimized'  # 优化后向量库名称（避免与旧库冲突）
try:
    # 加载已存在的优化向量库
    db = FAISS.load_local(
        key, cached_embedder, allow_dangerous_deserialization=True
    )
    print(f"\n成功加载优化后的向量库：{key}")
except:
    # 新建向量库并保存
    db = FAISS.from_documents(valid_chunks, cached_embedder)
    db.save_local(key)
    print(f"\n新建并保存优化后的向量库：{key}")

# --------------------------
# 4. 优化3：检索逻辑（增加相似度分数过滤，提升结果相关性）
# --------------------------
def retrieve_with_threshold(query: str, db: FAISS, k: int = 3, threshold: float = 0.8) -> list[tuple[Document, float]]:
    """
    优化检索：
    - 返回带相似度分数的结果
    - 过滤低相似度结果（分数>threshold视为无关）
    """
    # 带分数的检索（similarity_search_with_score返回：(Document, 相似度分数)，分数越低越相关）
    results = db.similarity_search_with_score(query, k=k)
    
    # 过滤低相似度结果
    # filtered_results = [
    #     (doc, score) for doc, score in results 
    #     if score <= threshold  # 只保留高相关结果（DashScope模型：score<0.8为高相关）
    # ]
    
    # print(f"\n检索完成：查询='{query}'，原始结果{len(results)}个，过滤后有效结果{len(filtered_results)}个")
    return results

# --------------------------
# 5. F1评估（修复原评估逻辑，基于文本匹配计算）
# --------------------------
def calculate_rag_f1(predictions: list[str], ground_truths: list[str]) -> dict:
    """
    修复F1计算逻辑：
    - 原sklearn方法不适用于文本片段匹配，改用“关键词匹配+完整度计算”
    - 更符合RAG场景的评估逻辑
    """
    # 步骤1：提取Ground Truth的核心关键词（基于您的标准答案，手动筛选关键特征）
    gt_keywords = [
        "早期（肾功能代偿期）",
        # "肾功能代偿期、CT 平扫无明显异常、增强 CT、肾动脉分支细小",
        "中期（肾功能失代偿期）",
        # "肾功能失代偿期、双肾体积缩小、长径 < 9cm、正常成人 10-12cm、肾实质密度均匀降低、皮髓质分界模糊"
        "晚期（尿毒症期）双肾明显萎缩"
    ]
    
    # 步骤2：计算每个预测结果的关键词命中数
    hit_details = []
    for pred in predictions:
        hit_count = sum(1 for keyword in gt_keywords if keyword in pred)
        hit_rate = hit_count / len(gt_keywords)  # 该预测的关键词命中率
        hit_details.append({"pred": pred, "hit_count": hit_count, "hit_rate": hit_rate})
    
    # 步骤3：计算精确率（Precision）：有效预测数/总预测数（有效=命中率≥50%）
    valid_preds = [d for d in hit_details if d["hit_rate"] >= 0.5]
    precision = len(valid_preds) / len(predictions) if predictions else 0.0
    
    # 步骤4：计算召回率（Recall）：总命中关键词数/总关键词数
    total_hit_keywords = sum(d["hit_count"] for d in hit_details)
    recall = total_hit_keywords / len(gt_keywords) if gt_keywords else 0.0
    
    # 步骤5：计算F1分数
    f1 = 2 * (precision * recall) / (precision + recall) if (precision + recall) else 0.0
    
    # 输出详细评估日志
    print("\n=== F1评估详细结果 ===")
    print(f"Ground Truth关键词总数：{len(gt_keywords)}")
    print(f"预测结果总数：{len(predictions)}，有效预测数（命中率≥50%）：{len(valid_preds)}")
    print(f"总命中关键词数：{total_hit_keywords}")
    print(f"精确率：{precision:.4f} | 召回率：{recall:.4f} | F1值：{f1:.4f}")
    # for i, detail in enumerate(hit_details):
    #     print(f"\n预测结果{i+1}（命中率：{detail['hit_rate']:.2%}）：")
    #     print(f"内容：{detail['pred'][:200]}...")
    
    return {"f1": f1, "precision": precision, "recall": recall}

# --------------------------
# 6. 执行优化后的完整流程
# --------------------------
if __name__ == "__main__":
    # 测试查询（与原查询一致）
    user_query = "高血压性肾损害CT 影像表现有哪些?"
    
    # 1. 优化检索（返回带分数的有效结果）
    retrieval_results = retrieve_with_threshold(
        query=user_query,
        db=db,
        k=3,  # 多返回几个结果，提高命中概率
        threshold=0  # 高相关阈值
    )
    
    # 2. 提取预测结果文本（用于F1计算）
    predictions = [doc.page_content for doc, _ in retrieval_results]
    print(predictions)
    # 3. Ground Truth（与原标准答案一致，确保评估基准不变）
    ground_truths = [
        "• 早期（肾功能代偿期）CT 平扫无明显异常，增强 CT 可见肾动脉分支细小；• 中期（肾功能失代偿期）双肾体积缩小（长径 < 9cm，正常成人 10-12cm），肾实质密度均匀降低，皮髓质分界模糊；• 晚期（尿毒症期）双肾明显萎缩，表面凹凸不平，肾实质变薄（<1cm），伴肾周脂肪间隙增宽。"
    ]
    
    # 4. 执行F1评估
    if predictions:
        calculate_rag_f1(predictions=predictions, ground_truths=ground_truths)
    else:
        print("\n无有效检索结果，无法计算F1值，请检查PDF路径或向量库！")
~~~

![image-20250829152116298](images/image-20250829152116298.png)

要将 RAG 系统的准确率从 50% 提升到 80%，需从**数据质量、文本处理、向量检索、评估逻辑**四个核心环节深度优化。以下是可落地的全流程方案，结合医疗场景特点（强专业性、对精准度要求高）设计：

------

### **一、核心优化方向**

| 环节         | 现状问题                                     | 优化目标                                      |
| ------------ | -------------------------------------------- | --------------------------------------------- |
| **PDF 解析** | 复杂格式（表格、嵌套标题）提取不完整         | 100% 还原医疗文档结构（标题、表格、段落关联） |
| **文本分片** | 片段切割破坏医疗知识完整性（如拆分诊断标准） | 按医疗语义（章节、诊断流程）精准分片          |
| **向量检索** | 相似度阈值模糊，低相关结果干扰               | 引入医疗领域向量模型 + 多维度过滤             |
| **评估逻辑** | 关键词匹配太简单，无法覆盖医疗专业判断       | 基于医疗指南的语义匹配 + 证据链验证           |

------

### 事例代码

~~~python
from langchain_community.document_loaders import PyPDFium2Loader
from pypdfium2 import PdfDocument, PdfPage # 底层调用强化解析
from langchain.schema import Document
from langchain.embeddings.dashscope import DashScopeEmbeddings
from langchain.embeddings import CacheBackedEmbeddings
from langchain.storage import LocalFileStore
from langchain_community.vectorstores import FAISS
# 改用更优的PDF加载器（替换PyPDFLoader）
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.schema import Document

def load_medical_pdf(pdf_path: str) -> list[Document]:
    """
    医疗PDF专用解析：
    - 保留表格结构（转为Markdown表格）
    - 修复标题层级（识别章节号：1.2.3 格式）
    - 关联段落与表格元数据
    """
    doc = PdfDocument(pdf_path)
    loader = PyPDFium2Loader(pdf_path)
    pages = loader.load()
    
    # 表格提取强化：识别PDF中的表格并转为Markdown
    for page in pages:
        page_num = page.metadata["page"] + 1
        pdf_page = doc.get_page(page_num - 1)
        tables = pdf_page.get_tables() # 底层API提取表格
        if tables:
            table_md = "\n".join([table.to_markdown() for table in tables])
            page.page_content = f"{page.page_content}\n\n{table_md}" # 表格拼接回文本
    
    # 标题层级修复：识别1.2.3格式章节号
    cleaned_pages = []
    for page in pages:
        content = page.page_content
        # 正则匹配章节号（如1.2.1 高血压性心脏病）
        content = re.sub(r"(\d+\.\d+\.\d+)\s+", r"### \1 ", content) 
        cleaned_doc = Document(
            page_content=content,
            metadata={"page": page.metadata["page"] + 1, "source": pdf_path}
        )
        cleaned_pages.append(cleaned_doc)
    
    print(f"解析完成：{len(cleaned_pages)}页，修复标题层级{len([1 for d in cleaned_pages if '### ' in d.page_content])}处")
    return cleaned_pages


from langchain.text_splitter import RecursiveCharacterTextSplitter

def medical_text_splitter(documents: list[Document]) -> list[Document]:
    """
    医疗专用分片规则：
    - 优先按医疗章节（### 1.2.3）、诊断分期（早期/中期/晚期）拆分
    - 最小片段包含完整诊断标准（如“室壁厚度≥12mm，正常成人约8-10mm”）
    """
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=600,
        chunk_overlap=100,
        separators=[
            "\n\n### ",  # 优先按三级标题拆分（医疗章节）
            "\n• 早期", "\n• 中期", "\n• 晚期", # 按诊断分期拆分
            "\n\n", "\n", " "
        ],
        length_function=len
    )
    
    # 强制合并小片段（确保诊断标准完整）
    merged = []
    for doc in documents:
        chunks = splitter.split_documents([doc])
        # 合并长度<300的片段（避免拆分诊断标准）
        for i in range(len(chunks)):
            if len(chunks[i].page_content) < 300 and i < len(chunks)-1:
                chunks[i+1].page_content = chunks[i].page_content + "\n" + chunks[i+1].page_content
            else:
                merged.append(chunks[i])
    
    print(f"分片完成：{len(merged)}个片段，其中完整诊断标准片段{len([c for c in merged if '≥' in c.page_content])}个")
    return merged


# 改用医疗专用嵌入模型（需申请对应API权限）
# embeddings = DashScopeEmbeddings(
#     model="dashscope-text-embedding-medical", # 医疗领域模型
#     api_key="your-api-key"
# )
embeddings = DashScopeEmbeddings(model="text-embedding-v2")

# 缓存优化（避免重复计算医疗术语）
store = LocalFileStore("./cache_medical/")
# cached_embedder = CacheBackedEmbeddings.from_bytes_store(
#     embeddings, store, namespace="medical-rag"
# )
cached_embedder = CacheBackedEmbeddings.from_bytes_store(
    embeddings, store, namespace=embeddings.model
)

def medical_retrieve(query: str, db: FAISS, k=5) -> list[Document]:
    """
    医疗专用检索：
    1. 向量相似度检索（Top 10）
    2. 过滤非医疗相关片段（通过关键词如“高血压”“CT影像”）
    3. 按章节号排序（优先同章节内容）
    """
    # 带分数检索
    results = db.similarity_search_with_score(query, k=10)
    
    # 过滤规则：必须包含医疗关键词
    medical_keywords = ["高血压", "CT影像", "靶器官", "肾功能", "左心室"]
    filtered = []
    for doc, score in results:
        if any(kw in doc.page_content for kw in medical_keywords):
            filtered.append((doc, score))
    
    # 按章节号排序（同章节优先）
    filtered.sort(key=lambda x: 
                  len(re.findall(r"### \d+\.\d+\.\d+", x[0].page_content)) > 0, 
                  reverse=True)
    
    # 取Top 3高相关结果
    final = [doc for doc, _ in filtered[:3]]
    print(f"检索完成：原始10个结果→过滤后{len(filtered)}个→最终3个（含医疗关键词+同章节优先）")
    return final

from sklearn.metrics import f1_score
from transformers import AutoTokenizer, AutoModelForSequenceClassification

# 加载医疗文本匹配模型（验证检索结果与指南的语义一致性）
tokenizer = AutoTokenizer.from_pretrained("bert-base-chinese-medical")
model = AutoModelForSequenceClassification.from_pretrained("bert-base-chinese-medical")

def medical_f1_evaluation(predictions: list[str], ground_truths: list[str]) -> dict:
    """
    医疗F1计算：
    1. 语义匹配（BERT模型对比检索结果与指南内容）
    2. 证据链验证（是否包含诊断标准的关键指标：如数值、分期）
    """
    # 关键指标提取（从标准答案中获取）
    gt_metrics = re.findall(r"(\d+cm|≥\d+mm|长径 < \d+cm)", " ".join(ground_truths))
    
    # 语义匹配得分（用医疗BERT计算文本相似度）
    inputs = tokenizer(
        predictions + ground_truths,
        padding=True,
        truncation=True,
        return_tensors="pt"
    )
    outputs = model(**inputs)
    similarity_scores = outputs.logits.softmax(dim=1)[:, 1].tolist() # 正类概率
    
    # 证据链验证（关键指标命中数）
    metric_hits = []
    for pred in predictions:
        hits = sum(1 for m in gt_metrics if m in pred)
        metric_hits.append(hits / len(gt_metrics) if gt_metrics else 0)
    
    # 综合F1计算（语义匹配*0.6 + 证据链*0.4）
    f1 = 0
    for s, m in zip(similarity_scores[:len(predictions)], metric_hits):
        combined = 0.6*s + 0.4*m
        f1 += combined
    f1 /= len(predictions) if predictions else 0
    
    print(f"医疗F1评估：语义匹配得分{similarity_scores[:3]} | 指标命中率{metric_hits}")
    return {"f1": f1, "similarity": similarity_scores, "metric_hits": metric_hits}


def medical_retrieve(query: str, db: FAISS, k=5) -> list[Document]:
    """
    医疗专用检索：
    1. 向量相似度检索（Top 10）
    2. 过滤非医疗相关片段（通过关键词如“高血压”“CT影像”）
    3. 按章节号排序（优先同章节内容）
    """
    # 带分数检索
    results = db.similarity_search_with_score(query, k=10)
    
    # 过滤规则：必须包含医疗关键词
    medical_keywords = ["高血压", "CT影像", "靶器官", "肾功能", "左心室"]
    filtered = []
    for doc, score in results:
        if any(kw in doc.page_content for kw in medical_keywords):
            filtered.append((doc, score))
    
    # 按章节号排序（同章节优先）
    filtered.sort(key=lambda x: 
                  len(re.findall(r"### \d+\.\d+\.\d+", x[0].page_content)) > 0, 
                  reverse=True)
    
    # 取Top 3高相关结果
    final = [doc for doc, _ in filtered[:3]]
    print(f"检索完成：原始10个结果→过滤后{len(filtered)}个→最终3个（含医疗关键词+同章节优先）")
    return final

from sklearn.metrics import f1_score
from transformers import AutoTokenizer, AutoModelForSequenceClassification

# 加载医疗文本匹配模型（验证检索结果与指南的语义一致性）
tokenizer = AutoTokenizer.from_pretrained("bert-base-chinese-medical")
model = AutoModelForSequenceClassification.from_pretrained("bert-base-chinese-medical")

def medical_f1_evaluation(predictions: list[str], ground_truths: list[str]) -> dict:
    """
    医疗F1计算：
    1. 语义匹配（BERT模型对比检索结果与指南内容）
    2. 证据链验证（是否包含诊断标准的关键指标：如数值、分期）
    """
    # 关键指标提取（从标准答案中获取）
    gt_metrics = re.findall(r"(\d+cm|≥\d+mm|长径 < \d+cm)", " ".join(ground_truths))
    
    # 语义匹配得分（用医疗BERT计算文本相似度）
    inputs = tokenizer(
        predictions + ground_truths,
        padding=True,
        truncation=True,
        return_tensors="pt"
    )
    outputs = model(**inputs)
    similarity_scores = outputs.logits.softmax(dim=1)[:, 1].tolist() # 正类概率
    
    # 证据链验证（关键指标命中数）
    metric_hits = []
    for pred in predictions:
        hits = sum(1 for m in gt_metrics if m in pred)
        metric_hits.append(hits / len(gt_metrics) if gt_metrics else 0)
    
    # 综合F1计算（语义匹配*0.6 + 证据链*0.4）
    f1 = 0
    for s, m in zip(similarity_scores[:len(predictions)], metric_hits):
        combined = 0.6*s + 0.4*m
        f1 += combined
    f1 /= len(predictions) if predictions else 0
    
    print(f"医疗F1评估：语义匹配得分{similarity_scores[:3]} | 指标命中率{metric_hits}")
    return {"f1": f1, "similarity": similarity_scores, "metric_hits": metric_hits}


if __name__ == "__main__":
    # 1. 加载PDF（强化版）
    pdf_path = "./常见慢性疾病.pdf"
    cleaned_pages = load_medical_pdf(pdf_path)
    
    # 2. 医疗语义分片
    valid_chunks = medical_text_splitter(cleaned_pages)
    
    # 3. 构建向量库（医疗专用模型）
    try:
        db = FAISS.load_local("medical_db", cached_embedder)
        print("加载已有医疗向量库")
    except:
        db = FAISS.from_documents(valid_chunks, cached_embedder)
        db.save_local("medical_db")
        print("新建医疗向量库")
    
    # 4. 医疗专用检索
    user_query = "高血压性肾损害CT影像表现有哪些?"
    retrieved_docs = medical_retrieve(user_query, db)
    
    # 5. 提取预测结果
    predictions = [doc.page_content for doc in retrieved_docs]
    
    # 6. 医疗级F1评估（用指南验证）
    ground_truths = [
        "• 早期（肾功能代偿期）CT平扫无明显异常，增强CT可见肾动脉分支细小；\
        • 中期（肾功能失代偿期）双肾体积缩小（长径 < 9cm，正常成人10-12cm），肾实质密度均匀降低，皮髓质分界模糊；\
        • 晚期（尿毒症期）双肾明显萎缩，表面凹凸不平，肾实质变薄（<1cm），伴肾周脂肪间隙增宽。"
    ]
    
    if predictions:
        eval_result = medical_f1_evaluation(predictions, ground_truths)
        print(f"最终医疗F1值：{eval_result['f1']:.2%}")
        # 若F1 < 0.8，自动触发增量训练（示例逻辑）
        if eval_result['f1'] < 0.8:
            print("F1未达标，触发增量训练...")
            # 这里可补充：从指南中提取缺失知识，更新向量库
    else:
        print("无有效结果，请检查PDF内容或查询词")
~~~

### Rag搜索的问题

1、检索效率低，检索结果不准确；

2、用户问题比较抽象或者概念比较模糊；

3、生成结果质量差，未忠实于检索文档的事

### 解决方案

1.Pre-Retrieval(预检索)优化

#### 1. 数据降维与语义浓缩

- **核心目标**：将原始文档集从 "全文检索" 转化为 "语义摘要检索"，通过压缩信息密度提升检索效率

- 实现逻辑

  ：

  - 对文档进行语义解析，提取关键实体、主题词和逻辑关系
  - 生成结构化摘要（如 JSON/XML 格式），保留文档核心语义要素
  - 建立摘要与原始文档的映射关系，支持结果回溯

#### . 摘要生成技术栈

| 技术类型       | 实现方式                                                   | 应用场景                 |
| -------------- | ---------------------------------------------------------- | ------------------------ |
| **抽取式摘要** | 通过 TF-IDF、TextRank 等算法提取文档中高权重句子           | 新闻、报告等结构清晰文本 |
| **生成式摘要** | 基于 Seq2Seq、BART 等 NLP 模型生成语义连贯的摘要           | 复杂文档、多源信息融合   |
| **结构化摘要** | 将文档转化为 "实体 - 属性 - 关系" 三元组（如知识图谱节点） | 技术文档、百科类内容     |
| **多模态摘要** | 融合文本、图像、音频等多源信息生成跨模态摘要               | 多媒体内容检索           |

~~~python
import re
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import networkx as nx
from typing import List, Tuple
import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords
import jieba  # 中文分词支持

# 下载必要的nltk数据
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

class ExtractiveSummarizer:
    """抽取式摘要生成器，支持TF-IDF和TextRank算法"""
    
    def __init__(self, language: str = 'english', 
                 stopwords_file: str = None,
                 num_sentences: int = 3,
                 similarity_threshold: float = 0.2):
        """
        初始化摘要生成器
        
        Args:
            language: 语言类型，支持 'english' 和 'chinese'
            stopwords_file: 自定义停用词文件路径
            num_sentences: 摘要句子数量
            similarity_threshold: 句子相似度阈值
        """
        self.language = language
        self.num_sentences = num_sentences
        self.similarity_threshold = similarity_threshold
        self.stop_words = self._load_stopwords(stopwords_file)
        
    def _load_stopwords(self, stopwords_file: str = None) -> set:
        """加载停用词表"""
        if self.language == 'chinese':
            # 中文停用词
            stop_words = set(['的', '了', '在', '是', '我', '有', '和', '就', '不', '人', '都', '一', '一个', '上', '也', '很', '到', '说', '要', '去', '你', '会', '着', '没有', '看', '好', '自己', '这'])
            if stopwords_file:
                with open(stopwords_file, 'r', encoding='utf-8') as f:
                    stop_words.update([line.strip() for line in f])
            return stop_words
        else:
            # 英文停用词
            stop_words = set(stopwords.words('english'))
            if stopwords_file:
                with open(stopwords_file, 'r', encoding='utf-8') as f:
                    stop_words.update([line.strip() for line in f])
            return stop_words
    
    def preprocess_text(self, text: str) -> str:
        """文本预处理"""
        if self.language == 'chinese':
            # 中文文本预处理
            text = re.sub(r'\s+', '', text)  # 去除多余空格
            text = re.sub(r'[^\u4e00-\u9fa5a-zA-Z0-9]', ' ', text)  # 保留中文、英文和数字
            return text
        else:
            # 英文文本预处理
            text = text.lower()
            text = re.sub(r'[^a-zA-Z0-9]', ' ', text)  # 保留英文和数字
            return text
    
    def tokenize_sentences(self, text: str) -> List[str]:
        """将文本分割成句子"""
        if self.language == 'chinese':
            # 中文句子分割
            sentences = re.split(r'[。！？；;!?]', text)
            sentences = [s.strip() for s in sentences if s.strip()]
            return sentences
        else:
            # 英文句子分割
            return sent_tokenize(text)
    
    def tokenize_words(self, sentence: str) -> List[str]:
        """将句子分词"""
        if self.language == 'chinese':
            # 中文分词
            return [word for word in jieba.cut(sentence) if word not in self.stop_words]
        else:
            # 英文分词
            return [word for word in word_tokenize(sentence) if word not in self.stop_words]
    
    def tfidf_summarize(self, text: str) -> str:
        """基于TF-IDF的抽取式摘要"""
        # 预处理文本
        processed_text = self.preprocess_text(text)
        
        # 分割句子
        sentences = self.tokenize_sentences(processed_text)
        if not sentences:
            return ""
        
        # 分词
        tokenized_sentences = [self.tokenize_words(sent) for sent in sentences]
        
        # 如果句子数量少于需要的摘要句子数，直接返回原文
        if len(sentences) <= self.num_sentences:
            return " ".join(sentences)
        
        # 计算TF-IDF
        vectorizer = TfidfVectorizer(
            tokenizer=lambda x: x, 
            lowercase=False,
            stop_words=None
        )
        sentence_vectors = vectorizer.fit_transform(tokenized_sentences)
        
        # 计算句子重要性（基于TF-IDF向量的模长）
        sentence_scores = []
        for i in range(len(sentences)):
            score = np.linalg.norm(sentence_vectors[i].toarray())
            sentence_scores.append((i, score))
        
        # 按分数排序
        sentence_scores.sort(key=lambda x: x[1], reverse=True)
        
        # 选择前N个句子
        top_sentence_indices = sorted([idx for idx, _ in sentence_scores[:self.num_sentences]])
        
        # 生成摘要
        summary = [sentences[i] for i in top_sentence_indices]
        return " ".join(summary)
    
    def textrank_summarize(self, text: str) -> str:
        """基于TextRank的抽取式摘要"""
        # 预处理文本
        processed_text = self.preprocess_text(text)
        
        # 分割句子
        sentences = self.tokenize_sentences(processed_text)
        if not sentences:
            return ""
        
        # 如果句子数量少于需要的摘要句子数，直接返回原文
        if len(sentences) <= self.num_sentences:
            return " ".join(sentences)
        
        # 分词并创建句子向量
        tokenized_sentences = [self.tokenize_words(sent) for sent in sentences]
        
        # 计算句子相似度矩阵
        similarity_matrix = np.zeros((len(sentences), len(sentences)))
        for i in range(len(sentences)):
            for j in range(len(sentences)):
                if i != j:
                    # 计算词重叠率作为相似度
                    similarity = self._calculate_sentence_similarity(
                        tokenized_sentences[i], tokenized_sentences[j])
                    similarity_matrix[i][j] = similarity
        
        # 构建TextRank图
        nx_graph = nx.from_numpy_array(similarity_matrix)
        scores = nx.pagerank(nx_graph)
        
        # 按分数排序
        ranked_sentences = sorted(((scores[i], s, i) for i, s in enumerate(sentences)), 
                                 reverse=True)
        
        # 选择前N个句子
        top_sentences = [ranked_sentences[i][1] for i in range(min(self.num_sentences, len(ranked_sentences)))]
        
        # 按原始顺序排序
        top_indices = [ranked_sentences[i][2] for i in range(min(self.num_sentences, len(ranked_sentences)))]
        ordered_summary = [top_sentences[top_indices.index(i)] for i in sorted(top_indices)]
        
        return " ".join(ordered_summary)
    
    def _calculate_sentence_similarity(self, sent1: List[str], sent2: List[str]) -> float:
        """计算两个句子的相似度"""
        if not sent1 or not sent2:
            return 0.0
        
        # 计算词重叠率
        common_words = set(sent1) & set(sent2)
        similarity = len(common_words) / (np.log(len(sent1)) + np.log(len(sent2)))
        
        return similarity
    
    def summarize(self, text: str, method: str = 'textrank') -> str:
        """
        生成摘要
        
        Args:
            text: 输入文本
            method: 摘要方法，支持 'tfidf' 和 'textrank'
            
        Returns:
            生成的摘要文本
        """
        if method.lower() == 'tfidf':
            return self.tfidf_summarize(text)
        elif method.lower() == 'textrank':
            return self.textrank_summarize(text)
        else:
            raise ValueError("Unsupported summarization method. Use 'tfidf' or 'textrank'.")


# 使用示例
if __name__ == "__main__":
    # 示例文本（中英文混合）
    sample_text = """
    Elasticsearch是一个基于Apache Lucene(TM)的开源搜索引擎。
    无论在开源还是专有领域，Elasticsearch都是目前最受欢迎的搜索引擎之一。
    它能够快速地存储、搜索和分析海量数据。Elasticsearch通常用于实现全文搜索功能，
    比如电商网站的搜索功能、企业级搜索应用等。它的特点包括分布式架构、实时搜索、
    水平扩展能力以及丰富的查询API。在RAG(检索增强生成)系统中，
    Elasticsearch常被用作检索引擎，帮助查找与用户问题相关的文档。
    然而，在实际应用中，Elasticsearch可能会遇到检索效率低和结果不准确的问题。
    为了解决这些问题，可以采用摘要索引等预检索优化技术，提高系统的性能和准确性。
    Extractive summarization is a technique that selects important sentences 
    from the original text to form a summary. This method is particularly 
    effective for news articles, technical reports, and other well-structured 
    documents. By using algorithms like TF-IDF and TextRank, extractive 
    summarization can identify key sentences without altering their original 
    wording. This ensures that the summary remains faithful to the original 
    content while reducing its length significantly.
    """
    
    
    # 初始化摘要生成器
    summarizer = ExtractiveSummarizer(language='chinese', num_sentences=5)
    
    # 使用TextRank生成摘要
    textrank_summary = summarizer.summarize(sample_text, method='textrank')
    print("TextRank摘要:")
    print(textrank_summary)
    print("\n")
    
    # 使用TF-IDF生成摘要
    tfidf_summary = summarizer.summarize(sample_text, method='tfidf')
    print("TF-IDF摘要:")
    print(tfidf_summary)    
~~~

#### 假设性问题索引

在传统的RAG系统中，查询的通常是简短的问题，而文档块要长得多，这会导致语义相似性的计算效果不佳，影响检索结果的准确性。

基本思路：

•让LLM为每个文档块生成N个假设性问题，并将这些问题以向量形式嵌入；

•在运行时，针对这个问题向量的索引进行查询搜索；

•检索后将假设性问题的对应文档块作为上下文发送给LLM以获取答案；

#### 多路召回

![image-20250604165018400](/Users/hanxiaobai/Library/Application Support/typora-user-images/image-20250604165018400.png)

~~~~
        template = """用户的问题是{input_and_answer},请你基于这个问题帮我生成3个不同问法"""
        prompt = PromptTemplate(input_variables=["input_and_answer"], template=template)
        data =tongyi.invoke(prompt=prompt)
        str=''
        for i in data['']:
        		str+= faiss.search(k=3,i)
        		
        template = """用户的问题是{input_and_answer},请你基于这个问题帮我生成3个不同问法"""
        		
      
~~~~



### 2.Post-Retrieval(后检索)优化

混合检索

![image-20250604165109801](/Users/hanxiaobai/Library/Application Support/typora-user-images/image-20250604165109801.png)

~~~python
import numpy as np
import faiss
from typing import List, Dict, Tuple, Union
from sklearn.feature_extraction.text import TfidfVectorizer
from sentence_transformers import SentenceTransformer
import torch
import jieba  # 中文分词支持
import json
from elasticsearch import Elasticsearch

class HybridRetriever:
    """混合检索器，结合向量检索和关键词检索"""
    
    def __init__(self, 
                 vector_model_name: str = "sentence-transformers/all-MiniLM-L6-v2",
                 es_host: str = "localhost",
                 es_port: int = 9200,
                 index_name: str = "document_index",
                 hybrid_weight: float = 0.7,
                 top_k: int = 10):
        """
        初始化混合检索器
        
        Args:
            vector_model_name: 向量模型名称
            es_host: Elasticsearch主机地址
            es_port: Elasticsearch端口
            index_name: Elasticsearch索引名称
            hybrid_weight: 向量检索权重(0-1之间)
            top_k: 返回结果数量
        """
        # 初始化向量模型
        self.vector_model = SentenceTransformer(vector_model_name)
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.vector_model.to(self.device)
        
        # 初始化关键词检索器
        self.es = Elasticsearch([{"host": es_host, "port": es_port}])
        self.index_name = index_name
        
        # 混合检索参数
        self.hybrid_weight = hybrid_weight
        self.top_k = top_k
        
        # 向量索引
        self.vector_index = None
        self.doc_id_to_vector_id = {}
        self.vector_id_to_doc_id = {}
        
    def build_vector_index(self, documents: List[Dict]):
        """
        构建向量索引
        
        Args:
            documents: 文档列表，每个文档是一个字典，包含id和content字段
        """
        # 提取文档内容和ID
        doc_contents = [doc["content"] for doc in documents]
        doc_ids = [doc["id"] for doc in documents]
        
        # 生成向量表示
        print("开始生成文档向量...")
        document_embeddings = self.vector_model.encode(doc_contents, show_progress_bar=True)
        
        # 初始化FAISS索引
        dimension = document_embeddings.shape[1]
        self.vector_index = faiss.IndexFlatIP(dimension)  # 使用内积作为相似度度量
        
        # 添加向量到索引
        for i, (doc_id, embedding) in enumerate(zip(doc_ids, document_embeddings)):
            self.doc_id_to_vector_id[doc_id] = i
            self.vector_id_to_doc_id[i] = doc_id
            
        self.vector_index.add(document_embeddings)
        print(f"向量索引构建完成，共{len(documents)}个文档")
        
    def index_documents_to_es(self, documents: List[Dict]):
        """
        将文档索引到Elasticsearch
        
        Args:
            documents: 文档列表，每个文档是一个字典
        """
        for doc in documents:
            self.es.index(index=self.index_name, id=doc["id"], body=doc)
        print(f"已将{len(documents)}个文档索引到Elasticsearch")
    
    def vector_search(self, query: str, top_k: int = None) -> List[Tuple[str, float]]:
        """
        向量检索
        
        Args:
            query: 查询文本
            top_k: 返回结果数量
            
        Returns:
            文档ID和相似度得分的列表
        """
        if top_k is None:
            top_k = self.top_k
            
        # 生成查询向量
        query_vector = self.vector_model.encode([query])[0].reshape(1, -1)
        
        # 执行向量检索
        distances, indices = self.vector_index.search(query_vector, top_k)
        
        # 获取文档ID和相似度得分
        results = []
        for i, idx in enumerate(indices[0]):
            if idx != -1:  # -1表示没有找到匹配
                doc_id = self.vector_id_to_doc_id[idx]
                score = float(distances[0][i])
                results.append((doc_id, score))
                
        return results
    
    def keyword_search(self, query: str, top_k: int = None) -> List[Tuple[str, float]]:
        """
        关键词检索
        
        Args:
            query: 查询文本
            top_k: 返回结果数量
            
        Returns:
            文档ID和得分的列表
        """
        if top_k is None:
            top_k = self.top_k
            
        # 构建Elasticsearch查询
        es_query = {
            "query": {
                "multi_match": {
                    "query": query,
                    "fields": ["content", "title^2"]  # 标题权重加倍
                }
            },
            "size": top_k
        }
        
        # 执行关键词检索
        response = self.es.search(index=self.index_name, body=es_query)
        
        # 解析结果
        results = []
        for hit in response["hits"]["hits"]:
            doc_id = hit["_id"]
            score = hit["_score"]
            results.append((doc_id, score))
            
        return results
    
    def hybrid_search(self, query: str, top_k: int = None, 
                      vector_weight: float = None) -> List[Dict]:
        """
        混合检索
        
        Args:
            query: 查询文本
            top_k: 返回结果数量
            vector_weight: 向量检索权重(0-1之间)
            
        Returns:
            混合检索结果，包含文档ID、内容、得分和来源
        """
        if top_k is None:
            top_k = self.top_k
            
        if vector_weight is None:
            vector_weight = self.hybrid_weight
            
        # 执行向量检索和关键词检索
        vector_results = self.vector_search(query, top_k=top_k*2)  # 扩大候选集
        keyword_results = self.keyword_search(query, top_k=top_k*2)
        
        # 构建文档ID到检索结果的映射
        vector_result_map = {doc_id: score for doc_id, score in vector_results}
        keyword_result_map = {doc_id: score for doc_id, score in keyword_results}
        
        # 收集所有唯一的文档ID
        all_doc_ids = set(vector_result_map.keys()).union(set(keyword_result_map.keys()))
        
        # 归一化得分
        vector_max_score = max(vector_result_map.values()) if vector_result_map else 1.0
        keyword_max_score = max(keyword_result_map.values()) if keyword_result_map else 1.0
        
        # 计算混合得分
        hybrid_scores = []
        for doc_id in all_doc_ids:
            # 获取向量得分和关键词得分
            vector_score = vector_result_map.get(doc_id, 0.0) / vector_max_score
            keyword_score = keyword_result_map.get(doc_id, 0.0) / keyword_max_score
            
            # 计算混合得分
            hybrid_score = vector_weight * vector_score + (1 - vector_weight) * keyword_score
            
            # 记录文档来源
            source = "vector" if doc_id in vector_result_map else "keyword"
            if doc_id in vector_result_map and doc_id in keyword_result_map:
                source = "both"
                
            hybrid_scores.append((doc_id, hybrid_score, source))
        
        # 按混合得分排序
        hybrid_scores.sort(key=lambda x: x[1], reverse=True)
        
        # 获取最终结果
        final_results = []
        for doc_id, score, source in hybrid_scores[:top_k]:
            # 从Elasticsearch获取文档内容
            doc = self.es.get(index=self.index_name, id=doc_id)["_source"]
            final_results.append({
                "id": doc_id,
                "content": doc["content"],
                "score": score,
                "source": source
            })
            
        return final_results


# 使用示例
if __name__ == "__main__":
    # 示例文档
    sample_documents = [
        {
            "id": "doc1",
            "title": "Elasticsearch教程",
            "content": "Elasticsearch是一个分布式搜索和分析引擎，常用于全文搜索、日志分析等场景。它提供了强大的查询能力和水平扩展能力。"
        },
        {
            "id": "doc2",
            "title": "向量检索介绍",
            "content": "向量检索是基于向量相似度的检索方法，能够捕捉语义信息，比传统关键词检索更准确。常见的相似度度量包括余弦相似度和内积。"
        },
        {
            "id": "doc3",
            "title": "RAG系统架构",
            "content": "RAG(检索增强生成)系统结合了检索和生成模型的优势，通过检索相关文档来增强生成模型的回答准确性和事实性。"
        },
        {
            "id": "doc4",
            "title": "混合检索方法",
            "content": "混合检索结合了向量检索和关键词检索的优势，能够在召回率和精确率之间取得更好的平衡。通常通过加权融合两种检索结果来实现。"
        },
        {
            "id": "doc5",
            "title": "LLM应用优化",
            "content": "大型语言模型(LLM)的应用优化包括提示工程、检索增强和输出后处理等技术，能够显著提高LLM的实用性和可靠性。"
        }
    ]
    
    # 初始化混合检索器
    retriever = HybridRetriever(
        vector_model_name="sentence-transformers/all-MiniLM-L6-v2",
        es_host="localhost",
        es_port=9200,
        index_name="knowledge_base",
        hybrid_weight=0.7,
        top_k=3
    )
    
    # 构建向量索引
    retriever.build_vector_index(sample_documents)
    
    # 索引文档到Elasticsearch
    retriever.index_documents_to_es(sample_documents)
    
    # 示例查询
    query = "如何提高RAG系统的检索准确性？"
    
    # 执行混合检索
    results = retriever.hybrid_search(query, top_k=3, vector_weight=0.6)
    
    # 打印结果
    print(f"查询: {query}")
    print("混合检索结果:")
    for i, result in enumerate(results, 1):
        print(f"\n{i}. 文档ID: {result['id']}")
        print(f"   来源: {result['source']}")
        print(f"   得分: {result['score']:.4f}")
        print(f"   内容: {result['content'][:100]}...")    
~~~

#### ReRanker模型重排

ReRanker模型又叫交叉编码器（Cross-Encoder）模型。输入句子对，模型进行深度理解和分析，捕捉句子之间的复杂语义关系，并输出一个分数。

~~~python
import torch
from typing import List, Dict, Tuple
from transformers import AutoModelForSequenceClassification, AutoTokenizer
from sentence_transformers import SentenceTransformer
import numpy as np
from tqdm import tqdm

class ReRanker:
    """RAG系统中的重排器，提升检索结果的相关性"""
    
    def __init__(self, 
                 model_name: str = "cross-encoder/ms-marco-MiniLM-L-6-v2",
                 device: str = None,
                 batch_size: int = 16,
                 use_fp16: bool = False):
        """
        初始化重排器
        
        Args:
            model_name: 重排模型名称
            device: 运行设备，如'cuda'或'cpu'
            batch_size: 批处理大小
            use_fp16: 是否使用半精度浮点数
        """
        self.model_name = model_name
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        self.batch_size = batch_size
        self.use_fp16 = use_fp16
        
        # 加载模型和分词器
        self.model = AutoModelForSequenceClassification.from_pretrained(model_name)
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        
        # 将模型移至指定设备
        self.model.to(self.device)
        if self.use_fp16:
            self.model = self.model.half()
        
        # 设置为评估模式
        self.model.eval()
        
    def rerank(self, 
               query: str, 
               documents: List[Dict], 
               top_k: int = None) -> List[Dict]:
        """
        对检索结果进行重排序
        
        Args:
            query: 用户查询
            documents: 检索结果列表，每个文档是一个字典，包含id和content字段
            top_k: 返回的结果数量，为None时返回所有结果
            
        Returns:
            重排序后的文档列表，按相关性降序排列
        """
        if not documents:
            return []
            
        # 准备输入数据
        inputs = [(query, doc["content"]) for doc in documents]
        
        # 分批处理
        scores = []
        for i in tqdm(range(0, len(inputs), self.batch_size), desc="重排序中"):
            batch = inputs[i:i+self.batch_size]
            
            # 编码输入
            encoded_inputs = self.tokenizer(
                [pair[0] for pair in batch],
                [pair[1] for pair in batch],
                padding=True,
                truncation=True,
                max_length=512,
                return_tensors="pt"
            )
            
            # 将数据移至设备
            encoded_inputs = {k: v.to(self.device) for k, v in encoded_inputs.items()}
            
            # 前向传播
            with torch.no_grad():
                outputs = self.model(**encoded_inputs)
                logits = outputs.logits
                
            # 获取分数（对于MS Marco模型，logits对应相关度分数）
            batch_scores = logits[:, 0].cpu().numpy()
            scores.extend(batch_scores)
        
        # 添加分数到文档
        for i, doc in enumerate(documents):
            doc["rerank_score"] = float(scores[i])
        
        # 按分数排序
        sorted_docs = sorted(documents, key=lambda x: x["rerank_score"], reverse=True)
        
        # 返回前k个结果
        if top_k is not None:
            sorted_docs = sorted_docs[:top_k]
            
        return sorted_docs


class HybridReRanker:
    """混合重排器，结合语义相似度和交叉编码器重排"""
    
    def __init__(self, 
                 cross_encoder_model: str = "cross-encoder/ms-marco-MiniLM-L-6-v2",
                 bi_encoder_model: str = "sentence-transformers/all-MiniLM-L6-v2",
                 cross_weight: float = 0.7,
                 device: str = None,
                 batch_size: int = 16):
        """
        初始化混合重排器
        
        Args:
            cross_encoder_model: 交叉编码器模型名称
            bi_encoder_model: 双向编码器模型名称
            cross_weight: 交叉编码器权重
            device: 运行设备
            batch_size: 批处理大小
        """
        self.cross_weight = cross_weight
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        
        # 初始化交叉编码器（重排器）
        self.cross_encoder = ReRanker(
            model_name=cross_encoder_model,
            device=self.device,
            batch_size=batch_size
        )
        
        # 初始化双向编码器（计算语义相似度）
        self.bi_encoder = SentenceTransformer(bi_encoder_model)
        self.bi_encoder.to(self.device)
        
    def rerank(self, 
               query: str, 
               documents: List[Dict], 
               top_k: int = None) -> List[Dict]:
        """
        混合重排序
        
        Args:
            query: 用户查询
            documents: 检索结果列表
            top_k: 返回的结果数量
            
        Returns:
            混合重排序后的文档列表
        """
        if not documents:
            return []
            
        # 使用交叉编码器重排
        cross_reranked_docs = self.cross_encoder.rerank(query, documents.copy())
        
        # 计算语义相似度分数
        query_embedding = self.bi_encoder.encode(query, convert_to_tensor=True)
        doc_embeddings = self.bi_encoder.encode(
            [doc["content"] for doc in documents], 
            convert_to_tensor=True,
            show_progress_bar=False
        )
        
        # 计算余弦相似度
        for i, doc in enumerate(documents):
            similarity = torch.cosine_similarity(query_embedding, doc_embeddings[i], dim=0)
            doc["semantic_score"] = float(similarity)
        
        # 构建ID到语义分数的映射
        semantic_score_map = {doc["id"]: doc["semantic_score"] for doc in documents}
        
        # 混合两种分数
        for doc in cross_reranked_docs:
            semantic_score = semantic_score_map.get(doc["id"], 0.0)
            doc["hybrid_score"] = (
                self.cross_weight * doc["rerank_score"] + 
                (1 - self.cross_weight) * semantic_score
            )
        
        # 按混合分数排序
        sorted_docs = sorted(cross_reranked_docs, key=lambda x: x["hybrid_score"], reverse=True)
        
        # 返回前k个结果
        if top_k is not None:
            sorted_docs = sorted_docs[:top_k]
            
        return sorted_docs


# 集成到RAG系统的示例
class RAGSystem:
    """集成检索和重排的RAG系统"""
    
    def __init__(self, retriever, reranker=None, retrieval_top_k: int = 20, rerank_top_k: int = 5):
        """
        初始化RAG系统
        
        Args:
            retriever: 检索器
            reranker: 重排器
            retrieval_top_k: 检索返回的结果数量
            rerank_top_k: 重排后返回的结果数量
        """
        self.retriever = retriever
        self.reranker = reranker
        self.retrieval_top_k = retrieval_top_k
        self.rerank_top_k = rerank_top_k
        
    def retrieve(self, query: str) -> List[Dict]:
        """
        执行检索和重排
        
        Args:
            query: 用户查询
            
        Returns:
            最终检索结果
        """
        # 第一步：检索
        retrieved_docs = self.retriever.hybrid_search(
            query, 
            top_k=self.retrieval_top_k
        )
        
        if not retrieved_docs:
            return []
            
        # 第二步：重排（如果有重排器）
        if self.reranker:
            reranked_docs = self.reranker.rerank(
                query, 
                retrieved_docs, 
                top_k=self.rerank_top_k
            )
            return reranked_docs
        else:
            # 如果没有重排器，直接返回检索结果
            return retrieved_docs[:self.rerank_top_k]


# 使用示例
if __name__ == "__main__":
    # 假设我们已经有一个混合检索器
    # retriever = HybridRetriever(...)
    
    # 初始化重排器
    reranker = ReRanker(
        model_name="cross-encoder/ms-marco-MiniLM-L-6-v2",
        device="cuda" if torch.cuda.is_available() else "cpu",
        batch_size=8
    )
    
    # 或者使用混合重排器
    hybrid_reranker = HybridReRanker(
        cross_encoder_model="cross-encoder/ms-marco-MiniLM-L-6-v2",
        bi_encoder_model="sentence-transformers/all-MiniLM-L6-v2",
        cross_weight=0.7
    )
    
    # 示例查询和文档
    query = "如何提高RAG系统的检索准确性？"
    sample_docs = [
        {
            "id": "doc1",
            "content": "RAG系统的性能优化包括多个方面，如检索器优化、生成器调整和后处理技术。检索准确性可以通过改进检索算法和索引结构来提升。"
        },
        {
            "id": "doc2",
            "content": "大型语言模型(LLM)的应用优化包括提示工程、检索增强和输出后处理等技术，能够显著提高LLM的实用性和可靠性。"
        },
        {
            "id": "doc3",
            "content": "混合检索结合了向量检索和关键词检索的优势，能够在召回率和精确率之间取得更好的平衡。通常通过加权融合两种检索结果来实现。"
        },
        {
            "id": "doc4",
            "content": "向量检索是基于向量相似度的检索方法，能够捕捉语义信息，比传统关键词检索更准确。常见的相似度度量包括余弦相似度和内积。"
        },
        {
            "id": "doc5",
            "content": "ReRanker模型可以对初始检索结果进行重新排序，通过学习查询和文档之间的语义关系，提高高相关性文档的排名。"
        }
    ]
    
    # 使用重排器
    reranked_docs = reranker.rerank(query, sample_docs, top_k=3)
    
    print(f"查询: {query}")
    print("重排结果:")
    for i, doc in enumerate(reranked_docs, 1):
        print(f"\n{i}. 文档ID: {doc['id']}")
        print(f"   重排分数: {doc['rerank_score']:.4f}")
        print(f"   内容: {doc['content'][:100]}...")
    
    # 或者使用混合重排器
    hybrid_reranked_docs = hybrid_reranker.rerank(query, sample_docs, top_k=3)
    
    print("\n混合重排结果:")
    for i, doc in enumerate(hybrid_reranked_docs, 1):
        print(f"\n{i}. 文档ID: {doc['id']}")
        print(f"   混合分数: {doc['hybrid_score']:.4f}")
        print(f"   交叉编码器分数: {doc['rerank_score']:.4f}")
        print(f"   语义相似度分数: {doc['semantic_score']:.4f}")
        print(f"   内容: {doc['content'][:100]}...")    
~~~

### rag评估

![image-20250604170359462](/Users/hanxiaobai/Library/Application Support/typora-user-images/image-20250604170359462.png)

### 1.对于 RAG 系统，有哪些关键的评估指标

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

召回率

~~~python
def calculate_recall(predictions, ground_truth, average='macro'):
    """
    计算召回率(Recall)
    
    参数:
    predictions: 模型预测结果列表
    ground_truth: 真实标签列表
    average: 多分类时的平均方式，可选'macro'(默认)、'micro'、'weighted'
    
    返回:
    recall: 召回率分数
    """
    # 确保预测结果和真实结果的数量一致
    if len(predictions) != len(ground_truth):
        raise ValueError("预测结果和真实结果的数量必须相同")
    
    # 获取所有类别
    classes = set(ground_truth)
    
    if average == 'micro':
        # 计算全局TP和FN
        true_positives = 0
        false_negatives = 0
        
        for pred, gt in zip(predictions, ground_truth):
            if pred == gt:
                true_positives += 1
            else:
                false_negatives += 1
        
        # 计算micro召回率
        if true_positives + false_negatives == 0:
            return 0.0
        return true_positives / (true_positives + false_negatives)
    
    else:
        # 按类别计算召回率
        class_recalls = {}
        
        for c in classes:
            # 计算当前类别的TP和FN
            true_positives = 0
            false_negatives = 0
            
            for pred, gt in zip(predictions, ground_truth):
                if gt == c:
                    if pred == c:
                        true_positives += 1
                    else:
                        false_negatives += 1
            
            # 计算当前类别的召回率
            if true_positives + false_negatives == 0:
                class_recalls[c] = 0.0
            else:
                class_recalls[c] = true_positives / (true_positives + false_negatives)
        
        # 根据平均方式返回结果
        if average == 'macro':
            # 简单平均
            return sum(class_recalls.values()) / len(class_recalls)
        elif average == 'weighted':
            # 加权平均
            class_counts = {c: ground_truth.count(c) for c in classes}
            total = sum(class_counts.values())
            return sum(class_recalls[c] * class_counts[c] / total for c in classes)
        else:
            raise ValueError("不支持的平均方式，请选择'macro'、'micro'或'weighted'")

# 示例用法
predictions = ["北京", "卢浮宫", "凡尔赛宫"]
ground_truth = ["埃菲尔铁塔", "卢浮宫", "凡尔赛宫"]

# 计算宏平均召回率
recall = calculate_recall(predictions, ground_truth, average='macro')
print(f"召回率: {recall:.2f}")

# 计算微平均召回率
recall_micro = calculate_recall(predictions, ground_truth, average='micro')
print(f"微平均召回率: {recall_micro:.2f}")
~~~

人工评估

![image-20250604170731230](/Users/hanxiaobai/Library/Application Support/typora-user-images/image-20250604170731230.png)

















## 后续优化方向（若扩展知识库）

1. **多 Chunk 管理**：若添加 “高血压诊断注意事项”“特殊人群（老年人）高血压诊断” 等内容，需按 “语义单元” 拆分（每个 Chunk 对应一个子主题），并通过元数据的`keywords`区分；

2. **混合检索**：结合 “关键词检索 + 向量检索”（如先通过关键词 “诊断” 过滤元数据，再用向量检索精准匹配），进一步提升效率；

3. **索引升级**：当 Chunk 数量超过 1000 个时，将 IndexFlatL2 替换为 IndexIVFFlat，并通过 “训练聚类中心” 优化检索速度。

   

   ~~~
pip install pypdf langchain langchain-community langchain-embeddings-dashscope faiss-cpu python-dotenv
   ~~~

   
   
   

   

   

   



