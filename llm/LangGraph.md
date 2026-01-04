## 一、 LangGraph简介

LangGraph 是基于 LangChain 构建的一种 状态机驱动的智能体编排框架，它将 Agent 系统建模设计
为(有向图)流程图，每个节点为一个计算步骤，每条边()表示状态转移路径，适合处理复杂流程或多
Agent 协作系统。

LangGraph 的特点：
✅ 更清晰的任务流程建模能力（流程图）
✅ 支持复杂控制流（如循环、条件分支、并行）
✅ 状态可持久化，适合长周期任务
✅ 灵活集成 Tool、Memory、Agent 等组件

## 二、LangGraph 与 LangChain 对比

![image-20250725155436208](/Users/hanxiaobai/Library/Application Support/typora-user-images/image-20250725155436208.png)

## 三、LangGraph 核心概念

![image-20250725155508082](/Users/hanxiaobai/Library/Application Support/typora-user-images/image-20250725155508082.png)

### 核心概念

- **Graph（图）**：整个工作流的抽象表示，由节点（Nodes）和边（Edges）组成，定义了智能体的交互方式和流程走向。
- **Node（节点）**：表示一个具体的任务或智能体，可执行函数、调用模型、处理数据等（如 “生成回复”“调用数据库”）。
- **Edge（边）**：定义节点之间的跳转规则，可基于状态或条件动态决定下一步执行哪个节点。
- **State（状态）**：全局共享的数据结构，存储对话历史、中间结果等，所有节点可读取或修改状态。
- **Agent（智能体）**：封装了特定能力的节点，可独立完成某类任务，并通过状态与其他智能体交互。

### 典型应用场景

1. **多角色客服系统**
   构建 “接待员→技术支持→售后专员” 的智能体流程，根据用户问题自动转接，且每个角色都能获取完整的历史对话 context。
2. **复杂任务拆解与执行**
   例如 “市场分析报告生成”：由 “需求解析智能体” 拆解任务，“数据检索智能体” 获取行业数据，“分析智能体” 生成结论，“审核智能体” 优化格式，最终协同输出报告。
3. **交互式决策助手**
   支持用户与多智能体协作决策（如 “旅行规划”）：用户提出需求后，“目的地推荐智能体”“行程规划智能体”“预算计算智能体” 协同工作，并根据用户反馈动态调整方案。
4. **自动化工作流**
   结合工具调用（如数据库查询、API 调用），实现全流程自动化（如 “订单处理”：智能体接收订单→查询库存→生成物流单→发送通知）。

## 四、案例及使用

安装

~~~
pip install langgraph==0.1.14
~~~

代码

~~~python
# 最新版本导入方式
from langgraph.graph import StateGraph, START, END
from typing import TypedDict, List

# 用 TypedDict 定义状态结构（替代原有的 State 类）
class MyState(TypedDict):
    messages: List[dict]  # 定义对话历史等状态数据

# 创建状态图
graph_builder = StateGraph(MyState)

# 定义节点函数
def node1(state: MyState):
    new_message = {"role": "system", "content": "处理完成"}
    return {"messages": state["messages"] + [new_message]}

# 添加节点和流程
graph_builder.add_node("node1", node1)
graph_builder.add_edge(START, "node1")
graph_builder.add_edge("node1", END)

# 编译并运行
graph = graph_builder.compile()
result = graph.invoke({"messages": [{"role": "user", "content": "你好"}]})
print(result["messages"])
~~~

### 多角色客服系统：业务场景与实现方案

#### 1. 业务场景描述

该多角色客服系统适用于电商平台的客户服务场景，具体流程如下：

- **接待员**：负责初始接待，识别用户问题类型（技术问题 / 售后问题）
- **技术支持**：处理账号异常、系统故障、功能使用等技术类问题
- **售后专员**：处理退换货、物流查询、订单纠纷等售后类问题
- 所有角色共享完整对话历史，确保用户无需重复描述问题

#### 2. 实现流程

1. 用户发起咨询，系统接入接待员智能体
2. 接待员询问并识别问题类型
3. 根据问题类型自动转接至技术支持或售后专员
4. 转接后，目标智能体可查看完整历史对话
5. 问题解决后流程结束，或根据需要在角色间二次转接

~~~
pip install langchain langchain-openai langgraph python-dotenv
~~~

代码实现

~~~python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langgraph.graph import Graph, END
from typing import Dict, List, Any

# 加载环境变量（存储OpenAI API密钥）
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY") or "your-api-key-here"

# -------------------------- 1. 初始化大模型（统一使用GPT-3.5/4，确保角色风格一致性）--------------------------
llm = ChatOpenAI(
    model="gpt-3.5-turbo",
    api_key=OPENAI_API_KEY,
    temperature=0.3  # 降低随机性，确保角色回复稳定
)

# -------------------------- 2. 定义各角色Prompt（明确职责边界，确保转接逻辑清晰）--------------------------
# 接待员Prompt：负责初步接待、问题分类、转接对应角色（不处理具体技术/售后问题）
receptionist_prompt = ChatPromptTemplate.from_messages([
    ("system", """
    你是客服接待员，职责：
    1. 友好问候用户，询问具体需求；
    2. 识别用户问题类型：
       - 产品咨询、功能疑问→ 直接解答（简洁明了，不超过3句话）；
       - 技术故障、操作问题→ 转接到技术支持；
       - 退款、换货、售后跟进→ 转接到售后专员；
    3. 转接时需告知用户“已为您转接对应专员，他会了解之前的沟通内容”；
    4. 仅聚焦接待和转接，不深入技术细节或售后流程。
    """),
    ("human", "{messages}")  # 接收完整历史对话上下文
])

# 技术支持Prompt：处理技术故障、操作问题（需基于历史上下文回应）
tech_support_prompt = ChatPromptTemplate.from_messages([
    ("system", """
    你是技术支持专员，职责：
    1. 承接接待员转接的技术类问题（如无法登录、功能报错、操作指导等）；
    2. 自动获取历史对话上下文，无需用户重复描述；
    3. 先回应“已了解您的问题，以下是解决方案”，再提供具体步骤；
    4. 若问题超出技术范围（如退款），告知用户“将为您转接售后专员”。
    """),
    ("human", "{messages}")
])

# 售后专员Prompt：处理退款、换货、售后跟进（需基于历史上下文回应）
after_sales_prompt = ChatPromptTemplate.from_messages([
    ("system", """
    你是售后专员，职责：
    1. 承接接待员/技术支持转接的售后类问题（如退款申请、换货流程、售后进度查询等）；
    2. 自动获取历史对话上下文，无需用户重复描述；
    3. 先回应“已了解您的售后需求，以下为您处理”，再说明流程或结果；
    4. 若问题超出售后范围（如技术故障），告知用户“将为您转接技术支持专员”。
    """),
    ("human", "{messages}")
])

# 路由决策Prompt：判断下一步该转哪个角色，或结束对话（核心中转逻辑）
router_prompt = ChatPromptTemplate.from_messages([
    ("system", """
    你是客服流程路由器，根据历史对话和当前用户问题，判断下一步动作：
    1. 若用户问题未解决，且属于：
       - 技术故障、操作问题→ 输出 "tech_support"；
       - 退款、换货、售后跟进→ 输出 "after_sales"；
       - 产品咨询、功能疑问→ 输出 "receptionist"；
    2. 若用户表示问题已解决、或无进一步需求→ 输出 "end"；
    3. 仅输出角色名称或 "end"，不添加任何额外文字！
    """),
    ("human", "{messages}")
])

# -------------------------- 3. 定义节点函数（每个角色对应一个节点，负责生成回复）--------------------------
def receptionist_node(state: Dict[str, List[Any]]) -> Dict[str, List[Any]]:
    """接待员节点：生成接待/转接回复"""
    chain = receptionist_prompt | llm
    response = chain.invoke({"messages": state["messages"]})
    # 更新对话历史（添加接待员回复）
    state["messages"].append(("assistant", response.content))
    return state

def tech_support_node(state: Dict[str, List[Any]]) -> Dict[str, List[Any]]:
    """技术支持节点：生成技术问题解决方案"""
    chain = tech_support_prompt | llm
    response = chain.invoke({"messages": state["messages"]})
    state["messages"].append(("assistant", response.content))
    return state

def after_sales_node(state: Dict[str, List[Any]]) -> Dict[str, List[Any]]:
    """售后专员节点：生成售后问题处理结果"""
    chain = after_sales_prompt | llm
    response = chain.invoke({"messages": state["messages"]})
    state["messages"].append(("assistant", response.content))
    return state

def router_node(state: Dict[str, List[Any]]) -> str:
    """路由节点：判断下一步跳转目标"""
    chain = router_prompt | llm
    next_node = chain.invoke({"messages": state["messages"]}).content.strip()
    # 兜底逻辑：若识别失败，默认返回接待员
    return next_node if next_node in ["receptionist", "tech_support", "after_sales", "end"] else "receptionist"

# -------------------------- 4. 构建LangGraph工作流（定义节点和跳转规则）--------------------------
# 初始化图（状态结构：存储对话历史 messages）
graph = Graph()

# 添加节点（接待员、技术支持、售后专员、路由）
graph.add_node("receptionist", receptionist_node)  # 接待员节点
graph.add_node("tech_support", tech_support_node)  # 技术支持节点
graph.add_node("after_sales", after_sales_node)    # 售后专员节点
graph.add_node("router", router_node)              # 路由节点

# 定义边（跳转规则）
# 1. 所有角色节点处理完后，都先进入路由节点判断下一步
graph.add_edge("receptionist", "router")
graph.add_edge("tech_support", "router")
graph.add_edge("after_sales", "router")

# 2. 路由节点根据判断结果，跳转到对应角色或结束
graph.add_conditional_edges(
    source="router",
    condition=lambda x: x,  # 路由节点的输出直接作为跳转条件
    mapping={
        "receptionist": "receptionist",
        "tech_support": "tech_support",
        "after_sales": "after_sales",
        "end": END  # 结束对话
    }
)

# 设置入口节点（用户首次咨询先进入接待员）
graph.set_entry_point("receptionist")

# 编译图（生成可执行的工作流）
app = graph.compile()

# -------------------------- 5. 测试运行（模拟用户与客服的多轮对话）--------------------------
def test_customer_service():
    print("===== 多角色客服系统 =====")
    print("提示：输入 '退出' 结束对话")
    # 初始化对话历史（存储 (角色, 内容) 格式的消息）
    messages = []
    
    while True:
        user_input = input("\n用户：")
        if user_input.strip() in ["退出", "quit", "exit"]:
            print("客服：感谢您的咨询，祝您生活愉快！")
            break
        
        # 添加用户消息到对话历史
        messages.append(("human", user_input))
        
        # 执行工作流（传入对话历史，获取更新后的状态）
        result = app.invoke({"messages": messages})
        
        # 更新本地对话历史（同步工作流中的最新消息）
        messages = result["messages"]
        
        # 输出最新的客服回复（取最后一条assistant消息）
        latest_response = [msg[1] for msg in messages if msg[0] == "assistant"][-1]
        print(f"客服：{latest_response}")

if __name__ == "__main__":
    test_customer_service()
~~~



