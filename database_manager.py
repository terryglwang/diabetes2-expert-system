# -*- coding: utf-8 -*-
"""
数据库管理模块
实现患者历史记录的保存、查询和管理
"""

import sqlite3
import json
from datetime import datetime
from typing import Optional, List, Dict, Any
from data_types import PatientInfo

DB_FILE = "diabetes_system.db"


class PatientRecord:
    """患者诊断记录"""
    def __init__(self, 
                 record_id: Optional[int] = None,
                 patient_name: str = "",
                 age: int = 0,
                 gender: str = "male",
                 diagnosis_date: Optional[str] = None,
                 diagnosis: str = "",
                 certainty: float = 0.0,
                 complications: List[Dict] = None,
                 treatments: List[Dict] = None,
                 used_rules: List[Dict] = None,
                 patient_data: Dict = None):
        self.record_id = record_id
        self.patient_name = patient_name
        self.age = age
        self.gender = gender
        self.diagnosis_date = diagnosis_date or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.diagnosis = diagnosis
        self.certainty = certainty
        self.complications = complications or []
        self.treatments = treatments or []
        self.used_rules = used_rules or []
        self.patient_data = patient_data or {}


class DatabaseManager:
    """数据库管理器"""
    
    def __init__(self, db_file: str = DB_FILE):
        self.db_file = db_file
        self._init_database()
    
    def _init_database(self):
        """初始化数据库表"""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        
        # 创建患者诊断记录表
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS patient_records (
                record_id INTEGER PRIMARY KEY AUTOINCREMENT,
                patient_name TEXT NOT NULL,
                age INTEGER,
                gender TEXT,
                diagnosis_date TEXT,
                diagnosis TEXT,
                certainty REAL,
                complications TEXT,
                treatments TEXT,
                used_rules TEXT,
                patient_data TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        conn.commit()
        conn.close()
    
    def save_record(self, record: PatientRecord) -> int:
        """保存患者诊断记录"""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO patient_records 
            (patient_name, age, gender, diagnosis_date, diagnosis, certainty, 
             complications, treatments, used_rules, patient_data)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            record.patient_name,
            record.age,
            record.gender,
            record.diagnosis_date,
            record.diagnosis,
            record.certainty,
            json.dumps(record.complications, ensure_ascii=False),
            json.dumps(record.treatments, ensure_ascii=False),
            json.dumps(record.used_rules, ensure_ascii=False),
            json.dumps(record.patient_data, ensure_ascii=False)
        ))
        
        record_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return record_id
    
    def get_records_by_patient(self, patient_name: str) -> List[PatientRecord]:
        """根据患者姓名查询历史记录"""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT record_id, patient_name, age, gender, diagnosis_date, 
                   diagnosis, certainty, complications, treatments, 
                   used_rules, patient_data
            FROM patient_records
            WHERE patient_name LIKE ?
            ORDER BY diagnosis_date DESC
        """, (f"%{patient_name}%",))
        
        records = self._fetch_records(cursor)
        conn.close()
        return records
    
    def get_all_records(self, limit: int = 100) -> List[PatientRecord]:
        """获取所有患者记录（最新的在前）"""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT record_id, patient_name, age, gender, diagnosis_date, 
                   diagnosis, certainty, complications, treatments, 
                   used_rules, patient_data
            FROM patient_records
            ORDER BY diagnosis_date DESC
            LIMIT ?
        """, (limit,))
        
        records = self._fetch_records(cursor)
        conn.close()
        return records
    
    def get_record_by_id(self, record_id: int) -> Optional[PatientRecord]:
        """根据记录ID获取单条记录"""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT record_id, patient_name, age, gender, diagnosis_date, 
                   diagnosis, certainty, complications, treatments, 
                   used_rules, patient_data
            FROM patient_records
            WHERE record_id = ?
        """, (record_id,))
        
        records = self._fetch_records(cursor)
        conn.close()
        return records[0] if records else None
    
    def _fetch_records(self, cursor) -> List[PatientRecord]:
        """从数据库游标中提取记录"""
        records = []
        for row in cursor.fetchall():
            record = PatientRecord(
                record_id=row[0],
                patient_name=row[1],
                age=row[2],
                gender=row[3],
                diagnosis_date=row[4],
                diagnosis=row[5],
                certainty=row[6],
                complications=json.loads(row[7]) if row[7] else [],
                treatments=json.loads(row[8]) if row[8] else [],
                used_rules=json.loads(row[9]) if row[9] else [],
                patient_data=json.loads(row[10]) if row[10] else {}
            )
            records.append(record)
        return records
    
    def delete_record(self, record_id: int) -> bool:
        """删除指定记录"""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        
        cursor.execute("DELETE FROM patient_records WHERE record_id = ?", (record_id,))
        affected = cursor.rowcount > 0
        conn.commit()
        conn.close()
        return affected
    
    def get_statistics(self) -> Dict[str, Any]:
        """获取系统统计数据"""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        
        # 总记录数
        cursor.execute("SELECT COUNT(*) FROM patient_records")
        total_records = cursor.fetchone()[0]
        
        # 各诊断类型分布
        cursor.execute("""
            SELECT diagnosis, COUNT(*) as count
            FROM patient_records
            GROUP BY diagnosis
            ORDER BY count DESC
        """)
        diagnosis_dist = {row[0]: row[1] for row in cursor.fetchall()}
        
        conn.close()
        
        return {
            "total_records": total_records,
            "diagnosis_distribution": diagnosis_dist
        }


def create_record_from_result(patient_data: Dict, result: Dict) -> PatientRecord:
    """从诊断结果创建PatientRecord对象"""
    return PatientRecord(
        patient_name=patient_data.get("name", "未知"),
        age=patient_data.get("age", 0),
        gender=patient_data.get("gender", "male"),
        diagnosis=result.get("diagnosis", {}).get("conclusion", ""),
        certainty=result.get("diagnosis", {}).get("certainty", 0),
        complications=result.get("complications", []),
        treatments=result.get("treatments", []),
        used_rules=result.get("used_rules", []),
        patient_data=patient_data
    )