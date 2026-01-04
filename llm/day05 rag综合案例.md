rag检索增强，基于本地知识库的检索。大模型出现幻觉问题

数据收集

   在数据收集里面选择2种，爬取（反爬处理方案，多线程爬取），数据量（大mongo、rabitmq、协程处理）   

数据处理

   三四种数据处理的方式，文档有多大，处理的具体是什么

数据切割

800   重复值30

向量化

存储到向量数据库

查询

用户输入问题-》查询向量数据库-》调用模型处理-》返回结果

优化

多轮对话memory优化, 10几轮对话

.add.Aimessage()

.add.HumanMessage()

读取memory中的信息，只获取最后2轮对话，重构memory

langchain  memory中有一个参数可以设置只保留最近的几轮

基于prompt优化

读取memory中的信息，写一个prompt，帮我提取以上对话在的重点内容的问答对，重构memory



问题优化

获取文章存入向量数据库的时候 atical_index，基于内容用prompt生成100个问题，{“问题1”：“地要霜？”}把问题以另外一个索引存入向量数据库，索引为question_index。当用户输入问题的时候，查询question_index，获取和当前问题相似度最高的3个问题，再根据这3个问题查询向量数据库答案

pip3 install faiss-cpu

1.获取文档

2.加载文档

3.文档切割

4.向量化处理存入向量数据库

5.从向量数据库中查询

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
 
# 加载文档并将其拆分成片段
doc = TextLoader("./doc/NBA新闻.txt",encoding='utf-8').load()
spliter = CharacterTextSplitter("\n",chunk_size=200, chunk_overlap=20)
chunks = spliter.split_documents(doc)
 # 创建向量存储
db = FAISS.from_documents(chunks, cached_embedder)
#以索引的方式保存
key = 'doctors'
db.save_local(key)
db = FAISS.load_local(key,self.cached_embedder,allow_dangerous_deserialization=True)
res = db.similarity_search("NBA冠军球队是哪个", k=3)

print(res)
~~~

~~~python
from langchain.document_loaders import TextLoader
from langchain.text_splitter import CharacterTextSplitter
from langchain.vectorstores import FAISS
import os

# 假设 cached_embedder 已经定义
# 加载文档并将其拆分成片段
doc = TextLoader("./doc/NBA新闻.txt", encoding='utf-8').load()
spliter = CharacterTextSplitter("\n", chunk_size=200, chunk_overlap=20)
chunks = spliter.split_documents(doc)

# 为每个片段添加元数据，记录其在原始文档中的位置
start_offset = 0
for chunk in chunks:
    chunk.metadata['start_offset'] = start_offset
    start_offset += len(chunk.page_content) - 20  # 考虑重叠部分

# 创建向量存储
db = FAISS.from_documents(chunks, cached_embedder)

# 以索引的方式保存
key = 'doctors'
db.save_local(key)
db = FAISS.load_local(key, cached_embedder, allow_dangerous_deserialization=True)

# 进行相似度搜索
res = db.similarity_search("NBA冠军球队是哪个", k=3)

# 根据搜索结果显示完整的上下文信息
def get_full_context(results, all_chunks):
    # 收集所有涉及的文档 ID
    doc_ids = set([result.metadata.get('source') for result in results])
    full_contexts = []
    for doc_id in doc_ids:
        # 找到该文档的所有相关片段
        relevant_chunks = [chunk for chunk in all_chunks if chunk.metadata.get('source') == doc_id]
        # 按起始偏移量排序
        relevant_chunks.sort(key=lambda x: x.metadata['start_offset'])
        # 找到搜索结果中最小和最大的起始偏移量
        min_offset = min([result.metadata['start_offset'] for result in results if result.metadata.get('source') == doc_id])
        max_offset = max([result.metadata['start_offset'] for result in results if result.metadata.get('source') == doc_id])
        # 提取完整的上下文
        context_chunks = [chunk for chunk in relevant_chunks if min_offset <= chunk.metadata['start_offset'] <= max_offset + len(chunk.page_content)]
        full_context = ''.join([chunk.page_content for chunk in context_chunks])
        full_contexts.append(full_context)
    return full_contexts

full_contexts = get_full_context(res, chunks)
for context in full_contexts:
    print(context)
~~~





faiss封装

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

添加数据

~~~python
# 导入所需的模块和类
from langchain.embeddings import CacheBackedEmbeddings
from langchain.storage import LocalFileStore
from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import FAISS
from langchain.embeddings.dashscope import DashScopeEmbeddings

from langchain_text_splitters import CharacterTextSplitter
from tools.mydb import db
 

class DataManage(APIView):
	def get(self,request):
			# 加载文档并将其拆分成片段
      doc = TextLoader("/static/doc/a.txt",encoding='utf-8').load()
      spliter = CharacterTextSplitter("\n",chunk_size=200, chunk_overlap=20)
      chunks = spliter.split_documents(doc)
      db.add(chunks,"doctors")
      return Response({"code":200})   
~~~

写一个vue页面

~~~
输入框
提交按钮
答案：
~~~

写一个接口

~~~python
class DataManage(APIView):
	def post(self,request):
			ask =request.data['ask']
			key = 'doctors'
      res=db.search(ask,key,3)
      # 定义一个模板
      pp = "问题是{ask}，答案是{answer}？"
      # 实例化模板类
      promptTemplate = PromptTemplate.from_template(pp)
     
      # 生成prompt
      prompt = promptTemplate.format(ask=ask,answer=res)
    
      # 实例化通义大模型
      tongyi = Tongyi()
      ret = tongyi.invoke(prompt)
      
			
      return Response({"code":200,"res":ret})   
~~~

旅游平台可利用 RAG 技术，根据用户输入的目的地、旅行时间、兴趣爱好等信息，从大量的旅游数据中检索相关内容，如景点介绍、美食推荐、住宿选择等，并将这些信息进行整合和生成，为用户定制个性化的旅游攻略。例如，用户计划去成都旅游 3 天，喜欢历史文化和美食，RAG 模型可以快速生成包含武侯祠、杜甫草堂等历史景点以及火锅、串串等美食推荐的详细攻略，基于以上需求用langchain+faiss向量数据库实现

~~~
1.数据采集
 （1）找一个网站，用requests+多线程1000页信息，用bs4解析出内容并且写入txt文档，50多万
 （2）从项目中mysql线路表中读取了20多万
 （3）旅游体验师word,excel,pdf游记，5万多条
2.数据处理
3.切割向量化
4.入库
5.查询
6.优化 
历史对话过多，方案：memory只取近期三轮，
问题不精准导致没有答案，方案：用采集到处理好的数据，生成100个问题，存入向量库，索引名search,当用户提问的时候，先根据输入去search索引中查找相似度最高的三个问题，然后根据问题去doctors查询答案，写prompt调用模型处理
~~~

\- 加载markdown

~~~python
#使用loader来加载markdown文本
from langchain_community.document_loaders import TextLoader

loader = TextLoader("loader.md")
print(loader.load())
~~~

\- 加载cvs

~~~python
#使用loader来加载cvs文件
from langchain_community.document_loaders.csv_loader import CSVLoader

loader = CSVLoader(file_path="loader.csv",source_column="Location")
data = loader.load()
print(data)
~~~

\- 加载html

安装lxml

~~~
pip3 install lxml
~~~

~~~python
#使用loader来加载cvs文件
from langchain_community.document_loaders import BSHTMLLoader

loader = BSHTMLLoader("loader.html")
data = loader.load()
print(data)
~~~

\- 加载JSON

安装jq

~~~
pip install jq
~~~

~~~python
#使用loader来加载json文件
from langchain_community.document_loaders import JSONLoader

loader = JSONLoader(
    file_path = "simple_prompt.json",jq_schema=".template",text_content=True
)
data = loader.load()
print(data)
~~~

\- 加载PDF

~~~
pip install pypdf
~~~

~~~python
#使用loader来加载pdf文件
from langchain_community.document_loaders import PyPDFLoader
loader = PyPDFLoader("loader.pdf")
pages = loader.load_and_split()
print(pages[0])
~~~

-加载doc/docx/wps

~~~python
pip3 install unstructured 
pip3 install python-doc 
pip3 install python-docx
pip3 install docx2txt
~~~

~~~python
from langchain_community.document_loaders import Docx2txtLoader

loader = Docx2txtLoader("doc/demo.docx")
data = loader.load()
print(data)
~~~

~~~
from langchain_community.document_loaders import UnstructuredExcelLoader

loader = UnstructuredExcelLoader("doc/demo.xlsx",mode="elements")
docs = loader.load()
print(docs)
~~~

用工厂模式把加载方式集成

~~~
1.抽象类，继承abc类，定义一个抽象方法
load_data

2.CsvLoad():
   def load_data(self,url):
   			from langchain_community.document_loaders.csv_loader import CSVLoader
        loader = CSVLoader(file_path=url,source_column="Location")
        data = loader.load()
        return data
        
        
  WordLoad()
  
  
 3.Factory工厂类
  class Factory():
      def get_class(self,url):
         arr =url.split(".")
         if arr[1] =='pdf':
              return PDFload()
          
       

~~~

memory优化

~~~python
import random
from langchain.memory import ConversationBufferMemory
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from langchain_community.llms import Tongyi
from langchain.schema import HumanMessage, AIMessage

# 初始化 ConversationBufferMemory
memory = ConversationBufferMemory(return_messages=True)

def limit_conversation_to_last_three(memory):
    """
    此函数用于限制 ConversationBufferMemory 中的对话为最近的三轮
    :param memory: ConversationBufferMemory 实例
    :return: 无，直接修改传入的 memory 对象
    """
    messages = memory.chat_memory.messages
    # 计算消息总数
    total_messages = len(messages)
    if total_messages > 8:  # 因为一轮对话包含一个 HumanMessage 和一个 AIMessage，三轮就是6条消息
        # 截取最近的6条消息
        new_messages = messages[-8:]
        # 清空原有的消息
        memory.chat_memory.clear()
        # 添加最近的6条消息
        for message in new_messages:
            if isinstance(message, HumanMessage):
                memory.chat_memory.add_user_message(message.content)
            elif isinstance(message, AIMessage):
                memory.chat_memory.add_ai_message(message.content)
                

class MemoryTest(APIView):
    def get(self, request):
             # 初始化大语言模型
        llm = Tongyi()

        # 定义 Prompt 模板，将 input 和 answer 合并成一个输入
        template = """{input_and_answer}"""
        prompt = PromptTemplate(input_variables=["input_and_answer"], template=template)


        # 初始化 LLMChain
        chain = LLMChain(llm=llm, prompt=prompt, memory=memory)

        # 获取用户输入
        user_input = request.GET.get('mes')
        if user_input:
            # 将用户输入添加到对话历史记录中
            memory.chat_memory.add_user_message(user_input)

            # 固定的答案内容
            content = "张三是一个很好的医生"

            # 合并输入
            combined_input = f"问题是{user_input},答案为{content},请从答案中选择和问题匹配的答案并组织语言返回结果,答案只返回组织后的语言"

            # 运行链生成响应
            res = chain.run(input_and_answer=combined_input)
            # 将 AI 响应添加到对话历史记录中
            memory.chat_memory.add_ai_message(res)
            limit_conversation_to_last_three(memory)
            return Response({"code": 200, 'res': res})
        else:
            return Response({"code": 400, 'message': "Missing 'mes' parameter in the request."})
~~~

自定义memory

~~~
memory=[]
def get():
    ask=request.GET.get("mes")
    str =''
    if len(memory)>0:
        for i in memory:
            str += i.ask +","+i.answer
    str+=ask     
    prompt="问题是{ask}"
    res = llm.invoke(prompt)
    memory.append({"user":ask,'answer':res})
    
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

