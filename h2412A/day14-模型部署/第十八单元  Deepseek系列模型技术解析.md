# 第十八单元  Deepseek系列模型技术解析
## **一、昨日知识点回顾**
```python
LangChain与LangGraph的区别
LangGraph概述
LangGraph基本术语
Graph API Basic
图执行的细粒度如何控制
持久化扩展
内存管理
人工介入
工具调用
子图
多智能体
```

---

## **二、考核目标**
```plain
了解DeepSeek简介
了解DeepSeek的秘密武器
了解DeepSeek提示词涉及核心
了解DeepSeek本地部署
了解DeepSeekAPI建设
了解DeepSeek行业应用
了解DeepSeek应用实例
```

---

## **三、本单元知识详讲**
### 18.1 国产AI黑马——DeepSeek简介
DeepSeek，全称**杭州深度求索**人工智能基础技术研究有限公司。

通俗讲，DeepSeek是一款**基于深度学习**的搜索引擎，可以帮助用户快速找到所需的信息,它通过分析上下文和意图来提高搜索结果的相关性,并且支持多种语言,使用户能够更方便地获取信息。

与搜索引擎来说，DeepSeek的核心优势在于其**对数据语义的理解**和**上下文关联功能**，从而能够提供更精准、流畅的翻译和更智能化的搜索与分析服务。

对于我们来说,DeepSeek不仅仅能够做到曾经AI所能做到的聊天对话，文本总结精炼，制作PPT等较为常见的用法,他同时能够做到**更深度的信息**供给工作。

譬如，在面对一个复杂的数学问题时，它不仅能给出答案，还能一步一步地解释解题**过程**,帮助你更好地理解。

> DeepSeek实现了推理模型
>

**DeepSeek的进步**

以前:指令模型「gpt-3.5-turbo、deepseek-V3」

![](assets\image-1745398584795.png)

现在:推理模型「deepseek-R1、ChatGPT o1、o3」

![](assets\1744763870826-d6e131fc-010d-4ba1-b141-758caa1cd6c3.png)

「脑内小剧场」必要性

![](assets\1744763966922-e407e01a-4896-468d-bd4b-7980e6370fe6.png)

「深度」的体现

![](assets\1744763998541-d4f75844-f092-4577-894d-6fc05f58da08.png)

### 18.2 DeepSeek的秘密武器——低成本高推理
#### 18.2.1 产品好
DeepSeek火「强👍」的本质

![](assets\1744764057857-530efcb3-9886-43be-893f-f748303e119a.png)

#### 18.2.2 性能好
DeepSeek模型性能

![](assets\1744764089302-81c6ae9d-f104-4914-8eec-472d41a32ffe.png)

AIME 2024 :AIME 2024竞赛

Codeforces :编程竞赛

GPQA Diamond :复杂问题解决MATH-500 :数学推理

MMLU :多任务语言理解

SWE-bench Verified Resolved:软件工程问题

论文链接： [https://github.com/deepseek-ai/DeepSeek-R1/blob/main/DeepSeek_R1.pdf](https://github.com/deepseek-ai/DeepSeek-R1/blob/main/DeepSeek_R1.pdf)

DeepSeek模型列表

![](assets\1744764179089-a44c5b9f-c3ee-4292-9771-7ea7814c39ae.png)

参考网址:

       官网:  [https://www.deepseek.com/](https://www.deepseek.com/)   ||  [https://ai.com/](https://ai.com/)
    
       接口文档：[https://api-docs.deepseek.com/zh-cn/](https://api-docs.deepseek.com/zh-cn/)

#### 18.2.3 算法好
##### 18.2.3.1 MOE专家混合模型：直觉 vs 实际
![](assets\1744764205104-78fa888a-ea98-4b9d-abe5-1cf439e45907.png)

**直觉上的专家混合模型**

**多个模型：**专家模型1、专家模型2、专家模型3

**分别训练：**数学专家模型｜编程专家模型｜翻译专家模型

**专家混合训练：**将多个模型合并训练

**实际上的专家混合模型**

**单个模型：**与标准LLM差异不大，只将部分层替换为了专家层

**单次训练：**训练方法与传统模型一样，只训练一次



**MOE技术架构**

MoE架构由两个主要部分组成：

**专家（Experts）**:一组独立的模型或神经网络，可以是同构或异构的。

**门控网络（Gating Network）**:一个选择机制，用来决定哪些专家应该处理输入数据。门控网络根据输入数据生成一组权重，这些权重用于加权组合各个专家的输出。

![](assets\1744764278304-93137851-70c6-445c-9c99-0fc482ee1666.png)

MoE技术整合多个专家模块，让模型能根据不同输入选择合适的专家处理，提高计算资源利用率与模型表达能力。

DeepSeek改进的MoE技术使用更细粒度的专家，并将部分专家设置为共享专家，更加**专业化**的同时提升模型的**泛化**能力。

##### 18.2.3.2 多头潜在自注意力（MLA）
MLA技术对注意力键值进行低秩联合压缩，减少推理时的键值缓存，降低内存占用。同时，对注意力查询进行低秩压缩，减少训练时的激活内存。在保持与标准多头注意力（MHA）相当性能的同时，显著**提高了推理和训练的效率**。

![](assets\1744764320338-a2e95a75-f2a1-4ba1-a314-f64733684f49.png)

##### 18.2.3.3 多词元预测（MTP）
MTP技术将预测范围扩展到未来的多个词元，使模型能够预规划其表示，提高数据利用效率，增强模型性能。在推理时，可用于推测解码，进一步**提高生成速度**。

![](assets\1744764350080-fabfffe9-dcc1-4e2f-82eb-bbc55fb05d91.png)

##### 18.2.3.4 分组相对策略优化（GRPO）
GRPO算法在训练的每个轮次中，对每个问题，从当前模型中采样G个回复，分别获取奖励并得到总的奖励分数，以指导模型参数的改进方向。

训练目标可分为三个部分：

① 模型预测的概率与奖励分数，决定了训练的主要方向；

② 限制每轮训练的更新幅度，提高稳定性；

③ 限制当前模型不过分偏离基模型，避免丢失预训练阶段获得的能力。

![](assets\1744764378223-7f65c64e-fa1d-4c2f-bbc6-8032bb2c6ef2.png)

##### 18.2.3.5 模型蒸馏
模型蒸馏（Model Distillation）是一种将大型复杂模型（教师模型）的知识迁移到小型轻量模型（学生模型）中的技术，**旨在压缩模型体积、提升推理效率，同时保持性能接近原模型**。

![](assets\1744764416805-3668ebe0-95ed-45c5-b1a3-f2dd051ddec8.png)

![](assets\1744764432080-03b26e0a-2413-4bdb-8403-0575ceff9c37.png)

### 18.3 提示词设计核心功能——少就是多
**推理模型提示词设计**

Deepseek官方提示库：DeepSeek 提示词样例

**万能Prompt = 角色 + 背景信息 + 任务**

> 背景信息给的越多越能让AI理解你的需求帮助你更好的完成任务。
>

1、保证提示清晰且具体 

2、必要的上下文要提供，不相关的要省略

3、尽量零示例或极少示例

4、使用 System/Developer 指令定位角色与风格 

5、通过指令控制回答长度与详细程度  

6、避免重复的“逐步思考”指示 

7、对重要结论做验证

千言万语汇聚成一句话就是：用人话清晰的表达出你的需求，时刻把他当成：这是一个能力很牛逼但不知道你想要什么的员工。

### 18.4 DeepSeek本地部署——企业级AI基建新范式
本地部署无非是两点: 第一点是数据安全  第二个点是省token

#### 18.4.1 Ollama安装与介绍
Ollama: 开源跨平台大模型工具。

对于想在个人电脑上尝试AI模型的开发人员和AI爱好者来说，Ollama是个不错的选择。

![](assets\1744764611348-4fa1f4bc-0a7c-4393-a0ee-9e44b011df90.png)



Ollama常用命令

ollama run deepseek-r1：下载或运行模型

ollama list：查看现有模型

参考网址: [https://ollama.com/](https://ollama.com/)

#### 18.4.2 VLLM安装与介绍
VLLM: 高效的大型语言模型推理和部署框架，主要用于提升大语言模型在GPU上的运行效率。

> 在魔搭白嫖虚拟环境
>

创建虚拟环境：python -m venv VLLM

激活虚拟环境：source VLLM/bin/activate

退出虚拟环境：deactivate

安装vllm: pip install vllm

模型安装:vllm serve deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B

```python
from openai import OpenAI

openai_api_key = "EMPTY"
openai_api_base = "http://127.0.0.1:8000/v1"

client = OpenAI(api_key=openai_api_key, base_url=openai_api_base)

instruction = """
你的任务是识别用户输入的信息，
提取出对应的时间(time)、地点(Locations)、人物(character)，
并以JSON格式输出。
"""

output_format = """
{
    "time": "提取的时间",
    "Locations": "提取的地点",
    "character": ["提取的人物1", "提取的人物2"]
}
"""

input_text = "今天晚上 我会和我的闺蜜小美一起去酒馆喝酒"

examples = """
示例1:
输入: 在北京，小明和小红在下午两点钟相约去公园散步。
输出: {"Locations": "北京", "character": ["小明", "小红"], "time": "下午两点钟"}

示例2:
输入: 在本周末，我常和我的同事王五一起去海洋公园玩耍。
输出: {"时间": "本周末", "地点": "海洋公园", "人物": ["我", "我的同事王五"]}
"""

prompt = f"""
{instruction}

输出格式要求:
{output_format}

{examples}

用户输入: {input_text}
"""

def get_completion(prompt, model="gpt-3.5-turbo"):
    messages = [{"role": "user", "content": prompt}]
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0,  # 模型输出的随机性，0表示随机性最小
    )
    print('response:', response)
    return response.choices[0].message.content

print(get_completion(prompt))
```

![](assets\1744764684108-8431c8e6-cd2c-4873-b3b3-71f640083543.png)

#### 18.4.3 性能大比拼：Ollama VS VLLM
![](assets\1744764737555-7d43bd67-ccb1-4e50-86b7-e936867047f8.png)

![](assets\1744764784003-121e1a37-7a6f-4e1b-9cc2-b364bdd8d1b7.png)

DeepSeek部署成本分析

![](assets\1744764824503-b29e2714-8e80-4a84-ae2c-a054d7f86942.png)

### 18.5 DeepSeek API建设——开发者生态赋能引擎
Ollama 本地API建设

```python
from openai import OpenAI

client = OpenAI(
    base_url='http://127.0.0.1:11434/v1/',
    api_key='xxxx'
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},

        {"role": "user", "content": "我今年18岁，我的舅舅今年38岁，我的爷爷今年72岁，我和舅舅一共多少岁了？"}],
    model='deepseek-r1:7b'
)

print(response.choices[0].message.content)

```

DeepSeek 原生API建设

```python
from openai import OpenAI

client = OpenAI(api_key="<your API key>", 
        base_url="https://api.deepseek.com")

response = client.chat.completions.create(
    model="deepseek-chat",
    messages=[
        {"role": "system", "content": "You are a helpful assistant"},
        {"role": "user", "content": "Hello"},
  ],
    max_tokens=1024,
    temperature=0.7,
    stream=False
)

print(response.choices[0].message.content)

```

### 18.6 DeepSeek行业应用——垂直领域突破路径
**基于道客云原生知识库平台的金融合规助手**

下图为知识库平台的业务流程图 ，用户将内部数据或资料输入知识库平台后，平台会将其分成块，并将它们全部嵌入，得到表示该数据的嵌入向量 。然后将这些向量存储在向量存储中。在使用时可以对向量存储 进行查询，以获取与用户的任务相关的可能块。然后将这些块填充到提示中，并生成结果。这种方法在实践中非常有效。

![](assets\1744765037171-3e96dd14-b7e0-4d7a-9f11-b2a6397743e7.png)

**苏商银行基于DeepSeek的大模型客服助手**

打造 “客服智能助手”赋能远程银行客户服务业务。 按照通话前、 通话中、 通话后的端到端业务流程闭环 ，形成事前知识库运营提效、事后质检守护，助力客服工作模式和效率的全面升级。

![](assets\1744765085280-ca01e3c1-b3cc-4be8-84cb-6002d6eb94de.png)

### 18.7 DeepSeek应用实战——场景化落地方法论
基于DeepSeek的RAG企业知识库问答系统

流程架构图

![](assets\1744765138738-8aad495d-9646-4ccd-bdda-6259090c1c80.png)

## **四、本单元知识总结**
```python
DeepSeek简介
DeepSeek的秘密武器
DeepSeek提示词涉及核心
DeepSeek本地部署
DeepSeekAPI建设
DeepSeek行业应用
DeepSeek应用实例
```





