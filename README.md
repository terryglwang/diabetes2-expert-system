# 2型糖尿病辅助诊疗专家系统 v4.0

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-2.3.0-green)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)

基于EMYCIN骨架系统的医疗诊断专家系统，集成Web界面、推理引擎、知识库管理和患者数据持久化功能。

---

## 📋 项目简介

本系统是一个完整的专家系统应用，用于辅助诊断2型糖尿病及其并发症评估。系统采用确定性因子推理机制，结合医学诊断规则库，为患者提供诊断建议和治疗方案推荐。

### 核心特性

- ✅ **EMYCIN骨架系统** - 经典专家系统架构
- ✅ **确定性因子推理** - 处理不确定性知识
- ✅ **Web图形界面** - 现代化响应式设计
- ✅ **患者管理** - 历史记录存储与查询
- ✅ **PDF报告导出** - 专业诊断报告生成
- ✅ **数据统计** - 诊断数据可视化
- ✅ **云端部署** - 支持华为云等多平台

---

## 🚀 快速开始

### 本地运行

```bash
# 1. 克隆项目
git clone https://github.com/your-username/diabetes-expert-system.git
cd diabetes-expert-system

# 2. 安装依赖
pip install -r requirements.txt

# 3. 启动应用
python app.py

# 4. 访问系统
# 浏览器打开 http://localhost:5000
```

### 命令行模式

```bash
python main.py
```

---

## 📁 项目结构

```
diabetes-expert-system/
│
├── app.py                    # Flask Web应用主程序
├── main.py                   # 命令行交互主程序
├── data_types.py             # 数据类型定义
├── inference_engine.py       # 推理引擎
├── knowledge_base.py         # 知识库（诊断规则）
├── explanation.py            # 解释系统
├── database_manager.py       # 数据库管理
│
├── templates/
│   └── index.html            # Web前端界面
│
├── requirements.txt          # Python依赖
├── Procfile                  # 云平台部署配置
│
├── 华为云部署指南.md          # 华为云部署教程
├── deploy_huaweicloud.sh     # 华为云一键部署脚本
├── Dockerfile                # Docker容器配置
├── docker-compose.yml        # Docker编排文件
│
└── tests/                    # 测试文件
    ├── test_system.py
    ├── test_web.py
    └── ...
```

---

## 🧠 系统架构

### 1. 知识表示

系统使用**产生式规则**表示医学诊断知识：

```
IF <条件1> AND <条件2> ... THEN <结论> WITH CF=<确定性因子>
```

示例规则：
```
R001: IF 空腹血糖≥7.0mmol/L THEN 糖尿病诊断 WITH CF=0.9
R002: IF 糖化血红蛋白≥6.5% THEN 糖尿病诊断 WITH CF=0.85
```

### 2. 推理机制

- **前向链推理** - 从症状推导结论
- **确定性因子计算** - CF(A∧B) = CF(A) × CF(B)
- **规则冲突消解** - 基于CF值排序
- **解释机制** - 提供诊断依据

### 3. 功能模块

```
用户输入 → 症状参数 → 推理引擎 → 诊断结论 → 治疗推荐
            ↓           ↓
         知识库 ←→ 规则匹配 ←→ CF计算
            ↓
         数据库存储
```

---

## 💊 功能说明

### 诊断功能

1. **糖尿病诊断**
   - 基于血糖、糖化血红蛋白等指标
   - 区分1型/2型糖尿病
   - 评估可信度

2. **并发症评估**
   - 糖尿病视网膜病变
   - 糖尿病肾病
   - 糖尿病神经病变
   - 心血管疾病风险

3. **治疗方案推荐**
   - 药物治疗建议
   - 生活方式干预
   - 个体化治疗策略

### 患者管理

- 历史记录存储
- 按姓名搜索
- 诊断统计
- 数据导出

---

## 🌐 Web界面功能

| 功能 | 说明 |
|------|------|
| 症状输入 | 表单化症状和检验结果输入 |
| 实时诊断 | 即时推理并显示结论 |
| 规则解释 | 展示触发的诊断规则 |
| 历史记录 | 查看和管理历史诊断 |
| 数据统计 | 诊断类型分布图表 |
| PDF导出 | 生成专业诊断报告 |

---

## 🔧 技术栈

### 后端
- **Python 3.8+** - 编程语言
- **Flask 2.3.0** - Web框架
- **SQLite** - 数据库
- **fpdf2** - PDF生成

### 前端
- **HTML5/CSS3/JavaScript** - 原生技术栈
- **响应式设计** - 支持移动端

### 部署
- **Gunicorn** - WSGI服务器
- **Nginx** - 反向代理
- **Docker** - 容器化
- **华为云** - 云平台

---

## 📊 数据库设计

### 患者记录表 (patient_records)

| 字段 | 类型 | 说明 |
|------|------|------|
| record_id | INTEGER | 主键，自增 |
| patient_name | TEXT | 患者姓名 |
| age | INTEGER | 年龄 |
| gender | TEXT | 性别 |
| diagnosis_date | TEXT | 诊断日期 |
| diagnosis | TEXT | 诊断结论 |
| certainty | REAL | 可信度 |
| complications | TEXT | 并发症（JSON） |
| treatments | TEXT | 治疗推荐（JSON） |
| used_rules | TEXT | 触发规则（JSON） |
| patient_data | TEXT | 完整数据（JSON） |
| created_at | TEXT | 创建时间 |

---

## 🚢 部署指南

### 华为云部署（推荐）

详细教程请查看 **[华为云部署指南.md](华为云部署指南.md)**

#### 快速部署

```bash
# 方式1：一键脚本部署
bash deploy_huaweicloud.sh

# 方式2：Docker部署
docker-compose up -d

# 方式3：手动部署
python app.py
```

### 其他平台

- **Render** - 支持 Procfile 自动部署
- **Heroku** - 使用 `heroku create` 部署
- **阿里云/腾讯云** - 参考 华为云部署指南.md

---

## 🧪 测试

```bash
# 运行所有测试
python -m pytest tests/

# 单个测试
python tests/test_system.py
python tests/test_web.py
```

---

## 📖 使用示例

### Web界面使用

1. 访问 `http://localhost:5000`
2. 填写患者信息和症状
3. 点击"开始诊断"
4. 查看诊断结论和治疗建议
5. 可导出PDF报告或保存历史记录

### API调用

```python
import requests

# 诊断接口
response = requests.post('http://localhost:5000/diagnose', json={
    "name": "张三",
    "age": 55,
    "gender": "male",
    "symptoms": {
        "polyuria": True,
        "polydipsia": True
    },
    "lab_results": {
        "fasting_glucose": 8.5,
        "hba1c": 7.2
    }
})

print(response.json())
```

---

## ⚠️ 注意事项

1. **医疗声明**：本系统仅供教学演示和辅助参考，不作为临床诊断依据
2. **数据安全**：生产环境建议配置访问控制和数据加密
3. **中文字体**：PDF功能需要系统中文字体支持
4. **数据库备份**：定期备份 `diabetes_system.db` 文件

---

## 🔄 版本历史

### v4.0 (2026-05-16)
- ✨ 新增患者历史记录管理
- ✨ SQLite数据库持久化
- ✨ 数据统计功能
- 🚀 华为云部署支持
- 📝 完善部署文档

### v3.0 - v3.1
- 💊 药物治疗推荐
- 🌐 Web图形界面
- 📄 PDF报告导出

### v2.0
- 🏥 并发症评估
- 📚 完整知识库

### v1.0
- 🎉 初始版本
- 🩺 基础诊断功能

---

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

---

## 📄 许可证

MIT License

---

## 👨‍💻 作者

教育项目 - 人工智能原理课程实践

---

## 🙏 致谢

- EMYCIN专家系统骨架
- Flask Web框架
- 华为云平台支持

---

**如有问题，请查阅 [华为云部署指南.md](华为云部署指南.md) 或提交 Issue**
