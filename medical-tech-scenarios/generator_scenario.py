from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Generator, List, Dict, Any
import datetime

# 假设已初始化FastAPI应用和数据库连接
app = FastAPI()

# 数据库模型
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:password@localhost/medical_db"
engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class PatientLabResult(Base):
    __tablename__ = "patient_lab_results"
    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, nullable=False)
    test_name = Column(String(100), nullable=False)
    result = Column(String(200))
    reference_range = Column(String(100))
    test_date = Column(DateTime, nullable=False)
    lab_id = Column(String(50))

# 依赖项
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 生成器函数：分页获取患者历史检查数据
def patient_lab_results_generator(
    db: Session, 
    patient_id: int, 
    page_size: int = 20
) -> Generator[List[Dict[str, Any]], None, None]:
    """
    生成器实现分页获取患者历史检查数据
    每次生成一页数据，避免一次性加载大量数据到内存
    """
    offset = 0
    while True:
        # 查询当前页数据
        results = db.query(PatientLabResult).filter(
            PatientLabResult.patient_id == patient_id
        ).order_by(PatientLabResult.test_date.desc()
        ).limit(page_size
        ).offset(offset
        ).all()
        
        if not results:
            break  # 没有更多数据时停止
        
        # 转换为字典列表
        data = [{
            "id": res.id,
            "test_name": res.test_name,
            "result": res.result,
            "reference_range": res.reference_range,
            "test_date": res.test_date.isoformat()
        } for res in results]
        
        yield data  # 返回当前页数据
        offset += page_size  # 准备下一页

# Pydantic模型
class LabResultsPage(BaseModel):
    page: int
    page_size: int
    results: List[Dict[str, Any]]
    has_more: bool

# API接口
@app.get("/api/patients/{patient_id}/lab-results", response_model=LabResultsPage)
def get_patient_lab_results(
    patient_id: int,
    page: int = 1,
    page_size: int = 20,
    db: Session = Depends(get_db)
):
    """
    获取患者的历史检查数据，使用生成器实现高效分页
    适用于患者有大量历史检查记录的场景
    """
    if page < 1:
        raise HTTPException(status_code=400, detail="页码必须大于等于1")
    
    # 创建生成器
    result_generator = patient_lab_results_generator(db, patient_id, page_size)
    
    # 获取指定页的数据
    current_page = 1
    results = []
    has_more = False
    
    for page_data in result_generator:
        if current_page == page:
            results = page_data
            # 检查是否有下一页
            try:
                next_page = next(result_generator)
                has_more = True
            except StopIteration:
                has_more = False
            break
        current_page += 1
    
    return {
        "page": page,
        "page_size": page_size,
        "results": results,
        "has_more": has_more
    }

# 生成器应用优势分析：
# 1. 内存高效：不需要一次性加载所有历史检查数据，尤其适合数据量庞大的场景
# 2. 响应迅速：第一页数据可以快速返回，无需等待所有数据加载完成
# 3. 按需加载：只在需要时才从数据库获取数据，减少数据库负载
# 4. 可扩展性：可以轻松调整分页大小，适应不同的网络环境和设备性能
