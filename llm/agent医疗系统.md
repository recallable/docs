## 1.agent介绍

Agent 智能体是人工智能和计算机科学中的核心概念，是指能在特定环境中自主执行任务或作出决策的实体4。以下是其相关介绍：

### 定义与原理

- **定义**：Agent 一词源于拉丁语 “Agere”，意为 “to do”3。在 LLM 语境下，Agent 可理解为能自主理解、规划决策并执行复杂任务的智能体3。基于大语言模型（LLM）的 AI Agent 会利用 LLM 进行记忆检索、决策推理和行动顺序选择等1。
- **原理**：AI Agent 以大型语言模型为核心，通过记忆、规划、工具、行动四个关键模块实现功能2。记忆模块让智能体具备记忆能力，能保留所学知识和交互习惯；规划模块可将复杂任务分解为多个子目标，并逐一规划和解决；工具模块使智能体能够利用各种工具，通过调用外部应用程序接口来扩展功能；行动模块则让智能体通过一系列有序步骤实施计划，回顾经验和记忆，规划策略，选择工具解决问题，并将结果呈现给用户2。

### 特点

- **自主性**：能在无直接外部干预时控制自身行为和内部状态，独立操作并做决策。
- **社会能力**：可与其他智能体（包括人类）交互和沟通，理解意图，在多智能体系统中协同工作。
- **反应性**：能感知环境并对变化快速反应，根据传感器输入或外部事件调整行为。
- **主动性**：不仅能响应环境，还能主动采取行动实现设计目标，预测未来事件并采取预防措施。
- **智能性**：可使用人工智能技术，如机器学习、自然语言处理、计算机视觉等，提升决策和问题解决能力。

### 应用场景

- **个人助理**：如智能手机上的语音助手，帮助用户设置提醒、搜索信息、订餐、购物、旅行规划等。
- **客户服务**：在线客服机器人自动回答用户常见问题，解决客户咨询。
- **智能家居**：控制家庭设备的智能系统，如智能恒温器、智能灯泡等，实现自动化控制和场景设置。
- **工业自动化**：在生产线上执行特定任务的机器人，提高生产效率和质量。
- **医疗辅助**：辅助医生进行诊断和治疗的智能系统，如分析医学影像、提供诊断建议等。

**医疗健康：从信息化到诊疗协同**

某三甲医院部署实在 Agent 后，构建起智能医疗助手体系：

**病历结构化**：自动提取电子病历关键指标，生成诊疗建议，医生文书工作时间减少 60%；

**科研加速**：通过 RAG 技术链接全球医学文献库，科研论文产出效率提升 3 倍；

**患者管理**：实时跟踪用药数据，自动发送复诊提醒，患者依从性提升 35%。

**人力资源：从流程自动化到人才管理革新**

实在 Agent 在 HR 领域的应用颠覆了传统模式：

**招聘场景**：通过垂类大模型 TARS 自动生成职位描述、面试问题和 Offer Letter，实现从需求到入职的全流程自动化；

**员工服务**：自动收集、分类和归档员工需求，生成数据分析报告，响应速度提升 200%；

**培训管理**：根据培训需求生成个性化材料，将分析结果落实到课程设计中，培训效率提升 40%。

**电商运营**：自动抓取商品信息、生成营销文案并同步发布到多平台，选品成功率从 35% 跃升至 68%；

![image-20250521150616838](/Users/hanxiaobai/Library/Application Support/typora-user-images/image-20250521150616838.png)



### 医疗领域智能 Agent 系统需求规格说明书

#### **1. 系统定位与目标**

- **定位**：构建基于 AI 的医疗辅助决策 Agent，用于辅助医生诊断、患者管理及医疗知识检索，提升诊疗效率与准确性。

- 核心目标

  ：

  - 为基层医疗机构提供标准化诊断支持，缓解优质医疗资源不足问题；
  - 辅助医生快速检索最新医学指南与病例数据，降低误诊率；
  - 实现患者全周期健康管理，提供个性化康复建议。

#### **2. 功能需求**

##### **2.1 临床诊断辅助模块**

- 症状分析与鉴别诊断

  ：

  - 接收患者主诉（文本 / 语音输入），结合病史、体征数据生成初步诊断列表；
  - 基于医学知识库（如 ICD-10、UpToDate）提供鉴别诊断依据，标注各疾病概率及关键排除指标。

- 检查建议生成

  ：

  - 根据初步诊断推荐必要的实验室检查（如血常规、影像检查），并解释检查目的（如 “排除 XX 疾病，因患者存在 XX 体征”）。

- 治疗方案推荐

  ：

  - 基于诊断结果生成一线治疗方案（药物 / 手术建议），自动规避药物相互作用（需对接药品数据库）；
  - 提供不同方案的循证医学证据等级（如 A 级推荐、专家共识）。

##### **2.2 医疗知识检索与更新模块**

- 智能问答系统

  ：

  - 支持自然语言查询（如 “糖尿病合并高血压的用药原则”），返回结构化答案（指南摘要 + 临床研究引用）；
  - 自动追踪 PubMed、NEJM 等权威期刊最新文献，定期更新知识库（如每周一次）。

- 病例库分析

  ：

  - 对院内历史病例进行匿名化分析，提取相似病例（如 “近 3 年本院 XX 疾病的治疗转归数据”），辅助医生制定个性化方案。

##### **2.3 患者管理与随访模块**

- 个性化健康档案

  ：

  - 整合电子病历、检查报告、用药记录，生成可视化健康时间轴；
  - 自动识别高危人群（如血糖控制不佳的糖尿病患者），触发随访提醒。

- 随访与康复指导

  ：

  - 基于病种生成标准化随访问卷（如术后恢复情况调查）；
  - 提供语音 / 文字形式的康复建议（如 “脑卒中患者需每日进行 XX 康复训练，频率为 XX”）。

##### **2.4 数据安全与隐私保护**

- 严格遵循 HIPAA、《个人信息保护法》，对患者数据进行加密存储（AES-256）与脱敏处理；
- 操作日志全程留痕，支持审计追踪（如谁在何时查询了哪份病例）。

Agent 系统实现完整的医疗决策流程，包括患者信息收集、诊断推理、治疗方案生成和药物相互作用检查。

#### **3. 技术需求**

##### **3.1 核心算法与模型**

- 多模态医学数据处理
  - NLP 模型：基于 BERT 微调的医疗文本理解（如症状提取、医学实体识别）；
  - 计算机视觉：辅助医学影像分析（如肺部 CT 结节检测，需对接 PACS 系统）。
- 决策推理引擎
  - 基于规则与概率图模型（如贝叶斯网络）的诊断推理，可解释性优先（需展示推理路径）；
  - 支持小样本学习，通过少量标注病例快速适配罕见病诊断。

##### **3.2 系统集成与接口**

- 对接医院现有系统：
  - HIS（医院信息系统）：获取患者基本信息、医嘱数据；
  - LIS（检验信息系统）：读取检查结果；
  - 支持 HL7、FHIR 等医疗数据交换标准。
- 外部服务对接：
  - 药品数据库（如 Drugbank）：获取药物相互作用、适应症信息；
  - 医学指南库（如 NCCN 指南）：实现指南内容的结构化解析。

##### **3.3 性能与可用性**

- 响应时间：诊断建议生成≤5 秒，复杂病例检索≤10 秒；
- 可用性：99.9%（支持 7×24 小时运行，故障时自动切换至备用节点）；
- 可扩展性：支持分布式部署，通过容器化（Docker）快速扩容。

#### **4. 非功能需求**

- 可解释性

  ：

  - 所有诊断建议需附带证据来源（如 “依据 2023 年 XX 指南，患者存在 XX 特征，故推荐 XX 治疗”）；
  - 提供可视化推理流程图，便于医生验证决策逻辑。

- 合规性

  ：

  - 通过国家药品监督管理局（NMPA）医疗 AI 产品认证；
  - 定期进行伦理审查（如涉及临床试验数据使用时）。

- 用户体验

  ：

  - 医生端界面支持快捷键、自定义模板，减少操作步骤；
  - 患者端 APP 提供语音交互、用药提醒推送（如 “今日需服用 XX 药物，剂量 XX”）。

#### **5. 迭代与优化路径**

- **Phase 1（3 个月）**：实现基础诊断辅助（常见慢性病，如高血压、糖尿病）+ 知识检索功能；
- **Phase 2（6 个月）**：扩展至专科疾病（如心血管、肿瘤），接入医学影像分析；
- **Phase 3（12 个月）**：整合多中心病例数据，优化罕见病诊断能力，支持科研数据挖掘。

### **1. 项目结构设计**

```plaintext
medical_agent/
├── core/                   # 核心业务逻辑
│   ├── models.py           # 数据模型
│   ├── services.py         # 核心服务层
│   ├── deepseek_inference.py  # DeepSeek模型推理
│   └── knowledge_base.py   # 知识库管理
		└── agent/base.py
├── api/                    # API接口
│   ├── urls.py             # API路由
│   └── views.py            # API视图
├── diagnostics/            # 诊断辅助模块
│   ├── rules.py            # 诊断规则引擎
│   └── utils.py            # 辅助工具
├── patients/               # 患者管理模块
├── config/                 # 配置文件
│   └── settings.py         # 项目设置
└── manage.py               # Django管理命令
```

### **2. 核心代码实现**

#### **2.1 DeepSeek 模型集成 (`core/deepseek_inference.py`)**

```python
import os
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

class DeepSeekMedicalAgent:
    def __init__(self, model_path=None, api_key=None):
        # 优先使用本地模型，否则使用API
        self.use_local = model_path is not None
        if self.use_local:
            self.tokenizer = AutoTokenizer.from_pretrained(model_path)
            self.model = AutoModelForCausalLM.from_pretrained(
                model_path, 
                torch_dtype=torch.float16,
                device_map="auto"
            )
        else:
            self.api_key = api_key
            # 初始化API客户端 (如OpenAI API)
        
    def generate_diagnosis(self, symptoms, history, exam_results):
        """生成诊断建议"""
        # 构建提示词
        prompt = self._build_prompt(symptoms, history, exam_results)
        
        if self.use_local:
            # 本地模型推理
            inputs = self.tokenizer(prompt, return_tensors="pt").to(self.model.device)
            outputs = self.model.generate(
                inputs.input_ids,
                max_length=1024,
                temperature=0.3,
                top_p=0.9,
                num_return_sequences=1
            )
            response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
        else:
            # API调用
            response = self._call_api(prompt)
            
        return self._parse_response(response)
    
    def _build_prompt(self, symptoms, history, exam_results):
        """构建医疗诊断提示词"""
        return f"""
        患者信息：
        - 症状: {symptoms}
        - 病史: {history}
        - 检查结果: {exam_results}
        
        请基于以上信息：
        1. 给出可能的诊断列表（按可能性排序）
        2. 每个诊断的关键支持和排除指标
        3. 推荐的下一步检查
        4. 初步治疗方案
        
        格式要求：
        诊断: [疾病名称1, 疾病名称2, ...]
        支持依据: [...]
        排除依据: [...]
        检查建议: [...]
        治疗方案: [...]
        """
    
    def _parse_response(self, response):
        """解析模型返回的非结构化文本为结构化数据"""
        # 实际应用中需要更复杂的解析逻辑
        lines = response.strip().split('\n')
        parsed = {}
        current_key = None
        
        for line in lines:
            if line.startswith('诊断:'):
                current_key = 'diagnosis'
                parsed[current_key] = line[3:].strip().split(', ')
            elif line.startswith('支持依据:'):
                current_key = 'supporting_evidence'
                parsed[current_key] = line[5:].strip().split(', ')
            elif line.startswith('排除依据:'):
                current_key = 'excluding_evidence'
                parsed[current_key] = line[5:].strip().split(', ')
            elif line.startswith('检查建议:'):
                current_key = 'tests'
                parsed[current_key] = line[5:].strip().split(', ')
            elif line.startswith('治疗方案:'):
                current_key = 'treatment'
                parsed[current_key] = line[5:].strip().split(', ')
            elif current_key and line.strip():
                parsed[current_key][-1] += ' ' + line.strip()
        
        return parsed
```

#### **2.2 数据模型设计 (`core/models.py`)**

```python
from django.db import models
from django.contrib.auth.models import User

class Patient(models.Model):
    GENDER_CHOICES = [('M', '男'), ('F', '女'), ('O', '其他')]
    
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    contact = models.CharField(max_length=20, blank=True)
    medical_history = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.name} ({self.id})"

class Diagnosis(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    symptoms = models.TextField()
    exam_results = models.TextField(blank=True)
    diagnosis_json = models.JSONField()  # 存储DeepSeek返回的结构化诊断
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def get_top_diagnosis(self):
        return self.diagnosis_json.get('diagnosis', [])[0] if self.diagnosis_json else None

class TreatmentPlan(models.Model):
    diagnosis = models.OneToOneField(Diagnosis, on_delete=models.CASCADE)
    plan_details = models.JSONField()
    approved = models.BooleanField(default=False)
    approved_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    approved_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
```

#### **2.3 诊断服务层 (`core/services.py`)**

```python
from .deepseek_inference import DeepSeekMedicalAgent
from .models import Patient, Diagnosis, TreatmentPlan
from django.db import transaction
from django.conf import settings

class MedicalDiagnosisService:
    def __init__(self):
        # 初始化DeepSeek代理
        model_path = settings.DEEPSEEK_MODEL_PATH  # 本地模型路径
        api_key = settings.DEEPSEEK_API_KEY        # API密钥
        self.agent = DeepSeekMedicalAgent(model_path, api_key)
    
    @transaction.atomic
    def create_diagnosis(self, patient_id, symptoms, exam_results, user):
        """创建诊断记录并调用AI模型"""
        patient = Patient.objects.get(id=patient_id)
        
        # 调用DeepSeek模型获取诊断
        diagnosis_data = self.agent.generate_diagnosis(
            symptoms=symptoms,
            history=patient.medical_history,
            exam_results=exam_results
        )
        
        # 保存诊断记录
        diagnosis = Diagnosis.objects.create(
            patient=patient,
            symptoms=symptoms,
            exam_results=exam_results,
            diagnosis_json=diagnosis_data,
            created_by=user
        )
        
        # 生成初步治疗方案
        treatment_plan = self._generate_treatment_plan(diagnosis)
        TreatmentPlan.objects.create(
            diagnosis=diagnosis,
            plan_details=treatment_plan
        )
        
        return diagnosis
    
    def _generate_treatment_plan(self, diagnosis):
        """基于诊断结果生成治疗方案（可扩展为更复杂的规则引擎）"""
        top_diagnosis = diagnosis.get_top_diagnosis()
        diagnosis_data = diagnosis.diagnosis_json
        
        # 简化的规则引擎示例
        if "高血压" in top_diagnosis:
            return {
                "plan": "建议使用ACEI/ARB类降压药，每日监测血压",
                "medications": ["缬沙坦 80mg", "氨氯地平 5mg"],
                "lifestyle": ["低盐饮食", "适量运动", "戒烟限酒"],
                "follow_up": "2周后复查血压"
            }
        elif "糖尿病" in top_diagnosis:
            return {
                "plan": "建议二甲双胍联合胰岛素治疗",
                "medications": ["二甲双胍 500mg tid", "胰岛素 10U qd"],
                "diet": "低碳水化合物饮食，控制总热量",
                "monitoring": "每日监测空腹及餐后血糖",
                "follow_up": "1个月后复查HbA1c"
            }
        else:
            return {
                "plan": "基于AI建议的治疗方案",
                "details": diagnosis_data.get("treatment", [])
            }
```

#### **2.4 API 接口设计 (`api/views.py`)**

```python
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .serializers import (
    PatientSerializer, 
    DiagnosisSerializer, 
    TreatmentPlanSerializer
)
from core.services import MedicalDiagnosisService
from django.shortcuts import get_object_or_404

class PatientListCreateView(generics.ListCreateAPIView):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer
    permission_classes = [IsAuthenticated]

class DiagnosisCreateView(generics.CreateAPIView):
    serializer_class = DiagnosisSerializer
    permission_classes = [IsAuthenticated]
    
    def perform_create(self, serializer):
        patient_id = self.kwargs.get('patient_id')
        service = MedicalDiagnosisService()
        
        # 创建诊断
        diagnosis = service.create_diagnosis(
            patient_id=patient_id,
            symptoms=serializer.validated_data['symptoms'],
            exam_results=serializer.validated_data.get('exam_results', ''),
            user=self.request.user
        )
        
        return Response(DiagnosisSerializer(diagnosis).data, status=status.HTTP_201_CREATED)

class TreatmentPlanDetailView(generics.RetrieveUpdateAPIView):
    queryset = TreatmentPlan.objects.all()
    serializer_class = TreatmentPlanSerializer
    permission_classes = [IsAuthenticated]
    
    def get_object(self):
        diagnosis_id = self.kwargs.get('diagnosis_id')
        return get_object_or_404(TreatmentPlan, diagnosis=diagnosis_id)
```

### **3. 配置与部署**

#### **3.1 环境配置 (`config/settings.py`)**



```python
# DeepSeek模型配置
DEEPSEEK_MODEL_PATH = "/path/to/deepseek-medical-model"  # 本地模型路径
DEEPSEEK_API_KEY = os.environ.get("DEEPSEEK_API_KEY")     # API密钥 (如果使用API)

# 启用医疗知识库
MEDICAL_KNOWLEDGE_BASE = {
    "local_db": "/path/to/medical_kb.db",
    "update_frequency": "weekly"  # 知识库更新频率
}

# 安全性配置
SECURE_SENSITIVE_DATA = ['diagnosis_json', 'treatment_plan']
```

### **1. Agent 核心架构设计**

#### **1.1 Agent 基类 (`core/agent/base.py`)**

```python
from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional

class Agent(ABC):
    """医疗领域智能Agent基类"""
    
    def __init__(self, knowledge_base, tools=None):
        self.knowledge_base = knowledge_base  # 知识库
        self.tools = tools or []              # 可用工具列表
        self.memory = []                      # 短期记忆
        self.long_term_memory = []            # 长期记忆
        
    @abstractmethod
    def plan(self, user_input: str) -> List[Dict[str, Any]]:
        """生成执行计划"""
        pass
    
    @abstractmethod
    def execute(self, plan: List[Dict[str, Any]]) -> Dict[str, Any]:
        """执行计划并返回结果"""
        pass
    
    def run(self, user_input: str) -> Dict[str, Any]:
        """运行完整的Agent工作流程"""
        # 1. 解析用户输入并添加到记忆
        self.memory.append({"role": "user", "content": user_input})
        
        # 2. 生成执行计划
        plan = self.plan(user_input)
        self.memory.append({"role": "plan", "content": plan})
        
        # 3. 执行计划
        result = self.execute(plan)
        self.memory.append({"role": "result", "content": result})
        
        # 4. 提取关键信息存入长期记忆
        self._update_long_term_memory(user_input, result)
        
        return result
    
    def _update_long_term_memory(self, input: str, result: Dict[str, Any]):
        """将重要信息存入长期记忆"""
        # 简化实现，实际应用中可使用向量数据库存储
        self.long_term_memory.append({
            "timestamp": datetime.now(),
            "input": input,
            "key_findings": result.get("key_findings", []),
            "actions": result.get("actions", [])
        })
```

#### **1.2 医疗 Agent 实现 (`core/agent/medical_agent.py`)**

```python
from .base import Agent
from ..deepseek_inference import DeepSeekMedicalAgent
from ..services import MedicalDiagnosisService
from ..knowledge_base import MedicalKnowledgeBase
import datetime

class MedicalDiagnosisAgent(Agent):
    """医疗诊断决策Agent"""
    
    def __init__(self, knowledge_base: MedicalKnowledgeBase, tools=None):
        super().__init__(knowledge_base, tools)
        self.deepseek_agent = DeepSeekMedicalAgent()
        self.diagnosis_service = MedicalDiagnosisService()
        
    def plan(self, user_input: str) -> List[Dict[str, Any]]:
        """生成诊断与治疗计划"""
        # 1. 分析用户输入，确定需要调用的工具和步骤
        analysis = self._analyze_user_input(user_input)
        
        # 2. 生成执行计划
        plan = []
        
        # 收集患者基本信息
        if "patient_info" not in analysis:
            plan.append({
                "name": "collect_patient_info",
                "parameters": {"input": user_input}
            })
        
        # 生成诊断
        if "symptoms" in analysis and "patient_id" in analysis:
            plan.append({
                "name": "generate_diagnosis",
                "parameters": {
                    "patient_id": analysis["patient_id"],
                    "symptoms": analysis["symptoms"],
                    "exam_results": analysis.get("exam_results", "")
                }
            })
            
            # 生成治疗方案
            plan.append({
                "name": "generate_treatment_plan",
                "parameters": {"diagnosis_id": "$prev_result.id"}  # $prev_result 引用前一步结果
            })
            
            # 检查药物相互作用
            if "medications" in analysis:
                plan.append({
                    "name": "check_drug_interactions",
                    "parameters": {"medications": analysis["medications"]}
                })
        
        return plan
    
    def execute(self, plan: List[Dict[str, Any]]) -> Dict[str, Any]:
        """执行计划并返回结果"""
        results = {}
        
        for step in plan:
            tool_name = step["name"]
            params = self._resolve_parameters(step["parameters"], results)
            
            # 根据工具名称调用相应的方法
            if tool_name == "collect_patient_info":
                results[tool_name] = self._collect_patient_info(params["input"])
            elif tool_name == "generate_diagnosis":
                results[tool_name] = self._generate_diagnosis(
                    params["patient_id"], 
                    params["symptoms"], 
                    params["exam_results"]
                )
            elif tool_name == "generate_treatment_plan":
                results[tool_name] = self._generate_treatment_plan(params["diagnosis_id"])
            elif tool_name == "check_drug_interactions":
                results[tool_name] = self._check_drug_interactions(params["medications"])
        
        return {
            "steps": results,
            "key_findings": self._extract_key_findings(results),
            "recommendations": self._generate_recommendations(results)
        }
    
    def _analyze_user_input(self, user_input: str) -> Dict[str, Any]:
        """分析用户输入，提取关键信息"""
        # 使用DeepSeek分析用户输入
        prompt = f"分析以下用户请求，提取患者ID、症状、检查结果和药物信息：\n{user_input}\n\n"
        prompt += "请以JSON格式返回结果：{patient_id: null, symptoms: '', exam_results: '', medications: []}"
        
        response = self.deepseek_agent.generate_diagnosis(prompt, "", "")
        return response.get("diagnosis_json", {})
    
    def _collect_patient_info(self, input: str) -> Dict[str, Any]:
        """收集患者基本信息"""
        # 实际应用中可以调用HIS系统或让用户补充信息
        return {"status": "pending", "message": "请补充患者基本信息（姓名、年龄、性别等）"}
    
    def _generate_diagnosis(self, patient_id: int, symptoms: str, exam_results: str) -> Dict[str, Any]:
        """生成诊断结果"""
        diagnosis = self.diagnosis_service.create_diagnosis(
            patient_id=patient_id,
            symptoms=symptoms,
            exam_results=exam_results,
            user=None  # 在实际应用中传入当前用户
        )
        
        return {
            "id": diagnosis.id,
            "diagnosis": diagnosis.get_top_diagnosis(),
            "details": diagnosis.diagnosis_json
        }
    
    def _generate_treatment_plan(self, diagnosis_id: int) -> Dict[str, Any]:
        """生成治疗方案"""
        # 从数据库获取诊断
        diagnosis = Diagnosis.objects.get(id=diagnosis_id)
        
        # 生成治疗方案
        treatment_plan = self.diagnosis_service._generate_treatment_plan(diagnosis)
        
        # 保存治疗方案
        treatment_obj, created = TreatmentPlan.objects.update_or_create(
            diagnosis=diagnosis,
            defaults={"plan_details": treatment_plan}
        )
        
        return {
            "id": treatment_obj.id,
            "plan": treatment_plan,
            "approved": treatment_obj.approved
        }
    
    def _check_drug_interactions(self, medications: List[str]) -> Dict[str, Any]:
        """检查药物相互作用"""
        # 查询知识库中的药物相互作用信息
        interactions = self.knowledge_base.check_drug_interactions(medications)
        
        return {
            "medications": medications,
            "interactions": interactions
        }
    
    def _extract_key_findings(self, results: Dict[str, Any]) -> List[str]:
        """从执行结果中提取关键发现"""
        findings = []
        
        if "generate_diagnosis" in results:
            diagnosis = results["generate_diagnosis"]
            findings.append(f"主要诊断: {diagnosis['diagnosis']}")
            
            # 添加支持证据
            for evidence in diagnosis["details"].get("supporting_evidence", []):
                findings.append(f"支持证据: {evidence}")
        
        if "generate_treatment_plan" in results:
            plan = results["generate_treatment_plan"]["plan"]
            if "medications" in plan:
                findings.append(f"推荐药物: {', '.join(plan['medications'])}")
        
        return findings
    
    def _generate_recommendations(self, results: Dict[str, Any]) -> List[str]:
        """生成最终建议"""
        recommendations = []
        
        if "generate_treatment_plan" in results:
            plan = results["generate_treatment_plan"]["plan"]
            recommendations.append(f"治疗方案: {plan.get('plan', '无明确方案')}")
            
            if "follow_up" in plan:
                recommendations.append(f"随访建议: {plan['follow_up']}")
        
        if "check_drug_interactions" in results:
            interactions = results["check_drug_interactions"]["interactions"]
            if interactions:
                recommendations.append("警告: 以下药物存在相互作用:")
                for interaction in interactions:
                    recommendations.append(f"- {interaction}")
        
        return recommendations
```

#### **1.3 医疗知识库 (`core/knowledge_base.py`)**

```python
import sqlite3
from typing import List, Dict, Any

class MedicalKnowledgeBase:
    """医疗知识库"""
    
    def __init__(self, db_path: str):
        self.db_path = db_path
        self._initialize_db()
        
    def _initialize_db(self):
        """初始化数据库"""
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        
        # 创建疾病表
        c.execute('''
        CREATE TABLE IF NOT EXISTS diseases (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            description TEXT,
            symptoms TEXT,
            diagnosis_criteria TEXT,
            treatment_guidelines TEXT
        )
        ''')
        
        # 创建药物表
        c.execute('''
        CREATE TABLE IF NOT EXISTS drugs (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            indications TEXT,
            contraindications TEXT,
            side_effects TEXT,
            interactions TEXT
        )
        ''')
        
        conn.commit()
        conn.close()
    
    def get_disease_info(self, disease_name: str) -> Dict[str, Any]:
        """获取疾病信息"""
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute("SELECT * FROM diseases WHERE name =?", (disease_name,))
        row = c.fetchone()
        conn.close()
        
        if row:
            return {
                "id": row[0],
                "name": row[1],
                "description": row[2],
                "symptoms": row[3],
                "diagnosis_criteria": row[4],
                "treatment_guidelines": row[5]
            }
        return {}
    
    def check_drug_interactions(self, medications: List[str]) -> List[str]:
        """检查药物相互作用"""
        if not medications or len(medications) < 2:
            return []
            
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        
        interactions = []
        # 简化实现，实际应用中需要更复杂的查询逻辑
        for i, drug1 in enumerate(medications):
            for drug2 in medications[i+1:]:
                c.execute("""
                    SELECT interactions FROM drugs 
                    WHERE name =? AND interactions LIKE ?
                """, (drug1, f"%{drug2}%"))
                row = c.fetchone()
                if row:
                    interactions.append(f"{drug1} 和 {drug2}: {row[0]}")
        
        conn.close()
        return interactions
    
    def update_knowledge(self, source: str):
        """从外部来源更新知识库"""
        # 实际应用中可以实现从医学文献、指南等更新知识库的逻辑
        pass
```

### **2. Agent 服务整合 (`core/services.py`)**

```python
from .agent.medical_agent import MedicalDiagnosisAgent
from .knowledge_base import MedicalKnowledgeBase

class MedicalAgentService:
    """医疗Agent服务"""
    
    def __init__(self):
        # 初始化知识库
        kb_path = settings.MEDICAL_KNOWLEDGE_BASE["local_db"]
        self.knowledge_base = MedicalKnowledgeBase(kb_path)
        
        # 初始化医疗Agent
        self.agent = MedicalDiagnosisAgent(self.knowledge_base)
    
    def process_user_request(self, user_input: str, patient_id: Optional[int] = None) -> Dict[str, Any]:
        """处理用户请求"""
        # 如果有患者ID，添加到请求中
        if patient_id:
            user_input = f"患者ID: {patient_id}. {user_input}"
        
        # 运行Agent
        result = self.agent.run(user_input)
        
        return result
```

### **3. API 接口扩展 (`api/views.py`)**

```python
from core.services import MedicalAgentService

class AgentRequestView(generics.CreateAPIView):
    """医疗Agent请求接口"""
    permission_classes = [IsAuthenticated]
    
    def post(self, request, *args, **kwargs):
        user_input = request.data.get("input", "")
        patient_id = request.data.get("patient_id")
        
        # 验证输入
        if not user_input:
            return Response({"error": "请提供请求内容"}, status=status.HTTP_400_BAD_REQUEST)
        
        # 处理请求
        service = MedicalAgentService()
        result = service.process_user_request(user_input, patient_id)
        
        return Response(result, status=status.HTTP_200_OK)
```

### **4. Agent 使用示例**

```python
# 初始化Agent服务
service = MedicalAgentService()

# 示例1: 诊断新患者
user_input = "患者男性，65岁，有高血压病史，主诉胸痛2小时，伴有恶心、出汗。"
result = service.process_user_request(user_input)

# 示例2: 为现有患者生成治疗方案
user_input = "请为该患者生成治疗方案"
result = service.process_user_request(user_input, patient_id=123)

# 示例3: 检查药物相互作用
user_input = "患者正在服用阿司匹林、氯吡格雷和辛伐他汀，这些药物有相互作用吗？"
result = service.process_user_request(user_input, patient_id=123)
```