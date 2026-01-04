from fastapi import FastAPI, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from pydantic import BaseModel
from functools import wraps
from typing import Dict, Any, Callable
import time
import json

# 假设已初始化FastAPI应用和数据库连接
app = FastAPI()

# 数据库模型 - 审计日志
class AuditLog(Base):
    __tablename__ = "audit_logs"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False)
    user_role = Column(String(50), nullable=False)  # doctor, nurse, admin, etc.
    action = Column(String(100), nullable=False)
    resource_type = Column(String(50))  # patient, record, prescription, etc.
    resource_id = Column(String(50))
    request_data = Column(String(1000))
    ip_address = Column(String(50))
    status = Column(String(20))  # success, failed
    error_message = Column(String(500))
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
    execution_time = Column(Float)  # 执行时间（秒）

# 审计日志装饰器
def audit_log(resource_type: str):
    """
    医疗操作审计日志装饰器
    记录医生/护士对患者数据的所有关键操作，用于合规性审计和追溯
    """
    def decorator(func: Callable):
        @wraps(func)
        async def wrapper(request: Request, *args, **kwargs):
            # 提取用户信息（实际应用中从认证系统获取）
            user_id = request.headers.get("X-User-ID", "unknown")
            user_role = request.headers.get("X-User-Role", "unknown")
            ip_address = request.client.host if request.client else "unknown"
            
            # 提取资源ID（通常从路径参数获取）
            resource_id = str(kwargs.get("id") or kwargs.get("patient_id") or "unknown")
            
            # 记录开始时间
            start_time = time.time()
            status = "success"
            error_message = None
            
            try:
                # 执行被装饰的函数
                result = await func(request, *args, **kwargs)
                return result
            except Exception as e:
                # 捕获异常信息
                status = "failed"
                error_message = str(e)[:490]  # 限制长度
                raise  # 重新抛出异常，不影响原有错误处理
            finally:
                # 计算执行时间
                execution_time = time.time() - start_time
                
                # 提取请求数据
                try:
                    request_data = await request.json()
                except:
                    request_data = dict(request.query_params)
                
                # 记录审计日志到数据库
                db = next(get_db())  # 获取数据库会话
                log_entry = AuditLog(
                    user_id=user_id,
                    user_role=user_role,
                    action=func.__name__,
                    resource_type=resource_type,
                    resource_id=resource_id,
                    request_data=json.dumps(request_data)[:990],  # 限制长度
                    ip_address=ip_address,
                    status=status,
                    error_message=error_message,
                    execution_time=execution_time
                )
                db.add(log_entry)
                db.commit()
        return wrapper
    return decorator

# Pydantic模型
class PrescriptionCreate(BaseModel):
    patient_id: int
    medications: List[Dict[str, Any]]
    instructions: str

class PrescriptionResponse(BaseModel):
    id: int
    patient_id: int
    created_by: int
    created_at: datetime.datetime
    status: str

# API接口 - 使用装饰器记录审计日志
@app.post("/api/prescriptions", response_model=PrescriptionResponse)
@audit_log(resource_type="prescription")  # 记录处方相关操作
async def create_prescription(
    request: Request,
    prescription: PrescriptionCreate,
    db: Session = Depends(get_db)
):
    """创建处方，装饰器会自动记录操作日志"""
    # 模拟创建处方的逻辑
    # 在实际应用中，这里会有处方验证和保存的逻辑
    created_by = int(request.headers.get("X-User-ID", 0))
    
    # 模拟数据库操作
    prescription_id = hash(time.time()) % 10000  # 模拟生成ID
    
    return {
        "id": prescription_id,
        "patient_id": prescription.patient_id,
        "created_by": created_by,
        "created_at": datetime.datetime.utcnow(),
        "status": "created"
    }

@app.put("/api/patients/{patient_id}/records")
@audit_log(resource_type="patient_record")  # 记录患者记录相关操作
async def update_patient_record(
    request: Request,
    patient_id: int,
    record_data: Dict[str, Any],
    db: Session = Depends(get_db)
):
    """更新患者记录，装饰器会自动记录操作日志"""
    # 模拟更新患者记录的逻辑
    return {
        "patient_id": patient_id,
        "status": "updated",
        "updated_fields": list(record_data.keys())
    }

# 装饰器应用优势分析：
# 1. 关注点分离：审计日志逻辑与业务逻辑分离，提高代码可维护性
# 2. 代码复用：同一类型的审计需求可以通过装饰器轻松复用
# 3. 合规性保障：确保所有关键医疗操作都有记录，满足医疗行业合规要求
# 4. 无侵入性：不需要修改业务逻辑代码即可添加审计功能
# 5. 灵活性：可以针对不同资源类型定制不同的审计策略
