from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Dict, Any, List, Optional
import re

# 假设已初始化FastAPI应用和数据库连接
app = FastAPI()

# 医疗数据验证与计算服务
class MedicalDataService:
    @staticmethod
    def validate_medical_id(medical_id: str) -> bool:
        """
        验证医疗ID格式（如病历号、检查单号等）
        不同医院可能有不同的格式规则
        """
        # 示例规则：字母H开头，后跟8位数字
        pattern = r'^H\d{8}$'
        return bool(re.match(pattern, medical_id))
    
    @staticmethod
    def calculate_bmi(height: float, weight: float) -> Dict[str, Any]:
        """
        计算BMI（身体质量指数）
        公式：BMI = 体重(kg) / 身高(m)的平方
        """
        if height <= 0 or weight <= 0:
            raise ValueError("身高和体重必须为正数")
            
        height_m = height / 100  # 转换为米
        bmi = round(weight / (height_m ** 2), 1)
        
        # 判断BMI分类
        if bmi < 18.5:
            category = "偏瘦"
            risk = "低"
        elif 18.5 <= bmi < 24:
            category = "正常"
            risk = "极低"
        elif 24 <= bmi < 28:
            category = "超重"
            risk = "中等"
        else:
            category = "肥胖"
            risk = "高"
            
        return {
            "bmi": bmi,
            "category": category,
            "health_risk": risk,
            "calculation": f"{weight}kg / ({height_m}m)^2 = {bmi}"
        }
    
    @staticmethod
    def validate_prescription_medication(
        medication: str, 
        dosage: str, 
        frequency: str, 
        patient_age: int,
        allergies: List[str] = None
    ) -> Dict[str, Any]:
        """
        验证处方药物的合理性
        包括剂量、频率是否适合患者年龄，以及是否存在过敏风险
        """
        allergies = allergies or []
        issues = []
        
        # 1. 检查过敏风险
        medication_allergens = {
            "青霉素": ["青霉素", "阿莫西林"],
            "头孢": ["头孢", "先锋霉素"],
            "磺胺类": ["磺胺", "复方新诺明"]
        }
        
        for allergen, meds in medication_allergens.items():
            if allergen in allergies and any(med in medication for med in meds):
                issues.append(f"患者对{allergen}过敏，处方中包含相关药物{medication}")
        
        # 2. 检查剂量合理性（简化示例）
        if patient_age < 12:
            # 儿童剂量检查
            if "mg" in dosage:
                try:
                    dose = float(re.findall(r'\d+\.?\d*', dosage)[0])
                    if dose > 500:
                        issues.append(f"儿童患者剂量{dosage}可能过高")
                except:
                    issues.append(f"剂量格式不正确: {dosage}")
        
        # 3. 检查用药频率
        freq_map = {
            "每日一次": 1,
            "每日两次": 2,
            "每日三次": 3,
            "每日四次": 4
        }
        
        if frequency not in freq_map:
            issues.append(f"用药频率格式不正确: {frequency}")
        elif patient_age > 65 and freq_map[frequency] > 3:
            issues.append(f"老年患者用药频率{frequency}可能过高")
        
        return {
            "valid": len(issues) == 0,
            "issues": issues,
            "safety_level": "safe" if len(issues) == 0 else 
                           "warning" if len(issues) < 2 else "high_risk"
        }
    
    @staticmethod
    def format_medical_date(date_str: str) -> Optional[str]:
        """
        标准化医疗日期格式
        支持多种输入格式，统一输出为YYYY-MM-DD
        """
        # 支持的日期格式
        formats = ['%Y-%m-%d', '%d/%m/%Y', '%m/%d/%Y', '%Y%m%d']
        
        for fmt in formats:
            try:
                date_obj = datetime.datetime.strptime(date_str, fmt)
                return date_obj.strftime('%Y-%m-%d')
            except ValueError:
                continue
                
        return None

# Pydantic模型
class BMICalculationRequest(BaseModel):
    height_cm: float  # 身高（厘米）
    weight_kg: float  # 体重（千克）

class MedicationValidationRequest(BaseModel):
    medication: str
    dosage: str
    frequency: str
    patient_age: int
    allergies: List[str] = []

# API接口
@app.post("/api/medical/calculate-bmi")
def calculate_bmi(request: BMICalculationRequest):
    """计算BMI指数，使用静态方法实现"""
    try:
        result = MedicalDataService.calculate_bmi(
            request.height_cm, 
            request.weight_kg
        )
        return {
            "success": True,
            "data": result
        }
    except ValueError as e:
        return {
            "success": False,
            "error": str(e)
        }

@app.post("/api/medical/validate-medication")
def validate_medication(request: MedicationValidationRequest):
    """验证处方药物合理性，使用静态方法实现"""
    result = MedicalDataService.validate_prescription_medication(
        request.medication,
        request.dosage,
        request.frequency,
        request.patient_age,
        request.allergies
    )
    return {
        "success": True,
        "data": result
    }

@app.get("/api/medical/validate-id/{medical_id}")
def validate_medical_id(medical_id: str):
    """验证医疗ID格式，使用静态方法实现"""
    is_valid = MedicalDataService.validate_medical_id(medical_id)
    return {
        "medical_id": medical_id,
        "is_valid": is_valid,
        "format_rule": "必须以H开头，后跟8位数字（例如：H12345678）"
    }

# 静态方法应用优势分析：
# 1. 代码组织性：将相关的医疗计算和验证功能组织在一个类中，提高可读性
# 2. 无需实例化：可以直接通过类名调用，无需创建对象，简化代码
# 3. 功能独立性：每个静态方法专注于单一功能，便于维护和测试
# 4. 资源效率：不需要创建类实例，节省内存资源
# 5. 医疗标准统一：确保整个系统使用相同的计算和验证逻辑，保证数据一致性
# 6. 可复用性：不同模块可以共享这些工具方法，避免代码重复
