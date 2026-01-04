from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Iterator, Dict, Any, List

# 假设已初始化FastAPI应用
app = FastAPI()

# 诊疗流程节点模型
class MedicalProcessStep:
    def __init__(self, step_id: str, name: str, status: str, description: str = None):
        self.step_id = step_id
        self.name = name
        self.status = status  # pending, in_progress, completed, failed
        self.description = description
        self.timestamp = datetime.datetime.utcnow()

# 诊疗流程迭代器
class PatientProcessIterator:
    def __init__(self, process_id: str, patient_id: int, db: Session):
        self.process_id = process_id
        self.patient_id = patient_id
        self.db = db
        self._steps = self._load_steps()
        self._index = 0
    
    def _load_steps(self) -> List[MedicalProcessStep]:
        """从数据库加载诊疗流程步骤"""
        # 实际应用中会从数据库查询
        # 这里模拟一个标准诊疗流程
        return [
            MedicalProcessStep(
                step_id=f"{self.process_id}_1",
                name="初诊问诊",
                status="completed",
                description="患者基本病情询问和记录"
            ),
            MedicalProcessStep(
                step_id=f"{self.process_id}_2",
                name="血液检查",
                status="completed",
                description="血常规、生化指标检查"
            ),
            MedicalProcessStep(
                step_id=f"{self.process_id}_3",
                name="影像检查",
                status="in_progress",
                description="X光和CT检查"
            ),
            MedicalProcessStep(
                step_id=f"{self.process_id}_4",
                name="专家会诊",
                status="pending",
                description="多学科专家会诊"
            ),
            MedicalProcessStep(
                step_id=f"{self.process_id}_5",
                name="治疗方案确定",
                status="pending",
                description="根据诊断结果确定治疗方案"
            )
        ]
    
    def __iter__(self) -> Iterator[MedicalProcessStep]:
        return self
    
    def __next__(self) -> MedicalProcessStep:
        if self._index < len(self._steps):
            step = self._steps[self._index]
            self._index += 1
            return step
        raise StopIteration
    
    def get_current_step(self) -> MedicalProcessStep:
        """获取当前正在进行的步骤"""
        for step in self._steps:
            if step.status == "in_progress":
                return step
        # 如果没有进行中的步骤，返回第一个未完成的步骤
        for step in self._steps:
            if step.status == "pending":
                return step
        return self._steps[-1] if self._steps else None

# Pydantic模型
class ProcessStepResponse(BaseModel):
    step_id: str
    name: str
    status: str
    description: str = None
    timestamp: datetime.datetime

class ProcessIterationResponse(BaseModel):
    process_id: str
    patient_id: int
    steps: List[ProcessStepResponse]
    current_step: ProcessStepResponse

# API接口
@app.get("/api/patients/{patient_id}/process/{process_id}", response_model=ProcessIterationResponse)
def get_patient_medical_process(
    patient_id: int,
    process_id: str,
    db: Session = Depends(get_db)
):
    """
    获取患者的诊疗流程，并使用迭代器遍历所有流程节点
    便于医生跟踪患者当前所处的诊疗阶段和后续步骤
    """
    # 创建迭代器
    process_iterator = PatientProcessIterator(process_id, patient_id, db)
    
    # 遍历所有步骤
    steps = []
    for step in process_iterator:
        steps.append({
            "step_id": step.step_id,
            "name": step.name,
            "status": step.status,
            "description": step.description,
            "timestamp": step.timestamp
        })
    
    # 获取当前步骤
    current_step = process_iterator.get_current_step()
    
    if not current_step:
        raise HTTPException(status_code=404, detail="未找到诊疗流程信息")
    
    return {
        "process_id": process_id,
        "patient_id": patient_id,
        "steps": steps,
        "current_step": {
            "step_id": current_step.step_id,
            "name": current_step.name,
            "status": current_step.status,
            "description": current_step.description,
            "timestamp": current_step.timestamp
        }
    }

# 迭代器应用优势分析：
# 1. 标准化流程：提供统一的方式遍历诊疗流程，确保不遗漏任何步骤
# 2. 状态清晰：明确标识当前步骤和后续步骤，便于医生了解患者所处阶段
# 3. 可扩展性：可以轻松添加新的流程步骤或修改现有步骤，不影响整体遍历逻辑
# 4. 灵活性：支持不同类型的诊疗流程（如门诊、住院、手术等）使用相同的迭代接口
