from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Dict, Any
import copy

# 假设已初始化FastAPI应用和数据库连接
app = FastAPI()

# 数据库模型
class ExaminationTemplate(Base):
    __tablename__ = "examination_templates"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    department = Column(String(50), nullable=False)
    template_data = Column(String(4000), nullable=False)  # 存储JSON格式的检查项目
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class PatientExamination(Base):
    __tablename__ = "patient_examinations"
    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, nullable=False)
    template_id = Column(Integer, ForeignKey("examination_templates.id"))
    examination_data = Column(String(4000), nullable=False)  # 基于模板的个性化检查数据
    status = Column(String(20), default="draft")  # draft, completed, reviewed
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    completed_at = Column(DateTime)

# Pydantic模型
class ExaminationItem(BaseModel):
    id: str
    name: str
    type: str  # text, number, select, boolean
    value: Any = None
    required: bool = False
    options: List[str] = []  # 对于select类型
    reference_range: Dict[str, Any] = {}  # 对于数值类型的参考范围
    notes: str = ""

class ExaminationTemplateResponse(BaseModel):
    id: int
    name: str
    department: str
    items: List[ExaminationItem]

class PatientExaminationRequest(BaseModel):
    patient_id: int
    template_id: int
    custom_items: List[Dict[str, Any]] = []  # 要添加的自定义项目

# 服务层
class ExaminationService:
    @staticmethod
    def get_template(db: Session, template_id: int) -> Dict[str, Any]:
        """获取检查模板"""
        template = db.query(ExaminationTemplate).filter(
            ExaminationTemplate.id == template_id,
            ExaminationTemplate.is_active == True
        ).first()
        
        if not template:
            raise HTTPException(status_code=404, detail="检查模板不存在")
            
        return {
            "id": template.id,
            "name": template.name,
            "department": template.department,
            "items": json.loads(template.template_data)
        }
    
    @staticmethod
    def create_from_template(
        db: Session, 
        patient_id: int, 
        template_id: int,
        custom_items: List[Dict[str, Any]] = []
    ) -> Dict[str, Any]:
        """
        基于模板创建患者检查单
        使用深浅拷贝结合的方式处理模板数据
        """
        # 获取模板
        template = ExaminationService.get_template(db, template_id)
        
        # 1. 对模板项目进行深拷贝 - 完全复制并独立于原模板
        # 这样修改患者检查项目不会影响原始模板
        examination_items = copy.deepcopy(template["items"])
        
        # 2. 处理自定义项目 - 添加或修改项目
        for custom in custom_items:
            item_id = custom.get("id")
            # 查找是否存在该项目
            found = False
            for item in examination_items:
                if item["id"] == item_id:
                    # 对找到的项目进行浅拷贝后修改 - 只修改需要变更的字段
                    updated_item = copy.copy(item)
                    updated_item.update(custom)
                    index = examination_items.index(item)
                    examination_items[index] = updated_item
                    found = True
                    break
            
            if not found and "name" in custom:
                # 添加新项目
                new_item = {
                    "id": custom.get("id", f"custom_{len(examination_items) + 1}"),
                    "name": custom["name"],
                    "type": custom.get("type", "text"),
                    "value": custom.get("value"),
                    "required": custom.get("required", False),
                    "is_custom": True  # 标记为自定义项目
                }
                examination_items.append(new_item)
        
        # 3. 保存患者检查单
        examination = PatientExamination(
            patient_id=patient_id,
            template_id=template_id,
            examination_data=json.dumps(examination_items),
            status="draft"
        )
        db.add(examination)
        db.commit()
        db.refresh(examination)
        
        return {
            "id": examination.id,
            "patient_id": patient_id,
            "template_id": template_id,
            "template_name": template["name"],
            "items": examination_items,
            "status": examination.status,
            "created_at": examination.created_at
        }

# API接口
@app.post("/api/examinations/create-from-template")
def create_examination_from_template(
    request: PatientExaminationRequest,
    db: Session = Depends(get_db)
):
    """
    基于检查模板创建患者检查单
    使用深浅拷贝结合的方式高效处理模板数据
    """
    return ExaminationService.create_from_template(
        db,
        request.patient_id,
        request.template_id,
        request.custom_items
    )

@app.get("/api/examinations/templates/{template_id}", response_model=ExaminationTemplateResponse)
def get_examination_template(
    template_id: int,
    db: Session = Depends(get_db)
):
    """获取检查模板详情"""
    template = ExaminationService.get_template(db, template_id)
    return template

# 深浅拷贝应用优势分析：
# 1. 数据独立性：深拷贝确保患者检查单数据独立于原始模板，修改不会相互影响
# 2. 性能优化：对不需要完全独立的部分使用浅拷贝，减少内存占用和处理时间
# 3. 灵活性：既能复用标准模板，又能方便地进行个性化修改
# 4. 数据一致性：保留模板的基础结构和约束，同时允许必要的定制
# 5. 资源效率：避免重复创建相同的基础结构，节省存储空间和处理资源
