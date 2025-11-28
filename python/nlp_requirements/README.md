# 需求文档智能解析系统

一个用于自动解析需求文档、提取关键信息的NLP工具。

## 功能特性

- ✅ **自动提取需求信息**：需求编号、标题、描述、优先级、负责人、状态等
- ✅ **多格式支持**：支持 TXT、Markdown、DOCX、PDF 等格式
- ✅ **批量处理**：支持批量处理目录中的多个文档
- ✅ **智能分类**：自动分类需求类型（功能需求、性能需求、接口需求等）
- ✅ **关系提取**：提取需求之间的依赖关系
- ✅ **统计摘要**：生成需求统计摘要
- ✅ **多格式导出**：支持导出为 JSON、CSV 格式

## 安装

### 基础版本（不需要NLP库）

```bash
# 只需要Python标准库，无需额外安装
```

### 高级版本（使用NLP）

```bash
# 安装spaCy
pip install spacy

# 下载中文模型
python -m spacy download zh_core_web_sm

# 或者使用多语言模型
python -m spacy download xx_ent_wiki_sm
```

### 支持更多文档格式

```bash
# 支持DOCX
pip install python-docx

# 支持PDF
pip install pdfplumber
# 或
pip install PyPDF2
```

## 使用方法

### 1. 命令行使用

#### 基础解析

```bash
# 解析单个文件
python -m nlp_requirements.main requirements.txt

# 解析目录中的所有TXT文件
python -m nlp_requirements.main ./docs/ -o output.json

# 导出为CSV
python -m nlp_requirements.main requirements.txt -o output.csv -f csv
```

#### 高级NLP解析

```bash
# 使用高级解析器（需要spaCy）
python -m nlp_requirements.main requirements.txt --advanced --summary
```

### 2. Python代码使用

#### 基础解析

```python
from nlp_requirements import RequirementsParser

parser = RequirementsParser()

# 解析文本
text = """
需求：REQ-001
CJ02坐标转化需求：wgs84和cj02坐标系均需要输出。
负责人：石楚
优先级：高
"""

requirements = parser.parse(text)

for req in requirements:
    print(f"需求编号: {req.req_id}")
    print(f"标题: {req.title}")
    print(f"负责人: {req.assignee}")
    print(f"优先级: {req.priority}")
```

#### 处理文档文件

```python
from nlp_requirements import DocumentProcessor

processor = DocumentProcessor()

# 处理单个文件
requirements = processor.process_file("requirements.txt")

# 批量处理目录
requirements = processor.process_directory("./docs/", pattern="*.txt")

# 导出结果
processor.export_to_json(requirements, "output.json")
processor.export_to_csv(requirements, "output.csv")
```

#### 高级NLP功能

```python
from nlp_requirements import AdvancedRequirementsParser

parser = AdvancedRequirementsParser(use_nlp=True)

requirements = parser.parse(text)

# 分类需求类型
for req in requirements:
    req_type = parser.classify_requirement_type(req)
    print(f"{req.req_id}: {req_type}")

# 生成统计摘要
summary = parser.generate_summary(requirements)
print(f"总需求数: {summary['total']}")
print(f"按优先级: {summary['by_priority']}")
```

## 需求文档格式

系统支持多种格式的需求文档，推荐格式：

### 格式1：编号格式

```
需求：REQ-001
CJ02坐标转化需求：wgs84和cj02坐标系均需要输出。
负责人：石楚
优先级：高
版本：v1.0
相关模块：X3, 坐标转换
```

### 格式2：列表格式

```
1. REQ-001: CJ02坐标转化需求
   描述：wgs84和cj02坐标系均需要输出
   负责人：石楚
   优先级：高
```

### 格式3：Markdown格式

```markdown
## 需求 REQ-001

**标题**: CJ02坐标转化需求

**描述**: wgs84和cj02坐标系均需要输出

**负责人**: 石楚

**优先级**: 高
```

## 提取的信息

系统可以自动提取以下信息：

- **需求编号** (req_id): REQ-001, REQ-002 等
- **标题** (title): 需求标题
- **描述** (description): 详细描述
- **优先级** (priority): 高/中/低
- **负责人** (assignee): 负责人姓名
- **状态** (status): 待开发/开发中/已完成
- **版本** (version): 版本号
- **相关模块** (related_modules): 涉及的模块列表
- **依赖项** (dependencies): 依赖的其他需求
- **创建日期** (created_date): 日期信息

## 输出格式

### JSON格式

```json
[
  {
    "req_id": "REQ-001",
    "title": "CJ02坐标转化需求",
    "description": "wgs84和cj02坐标系均需要输出...",
    "priority": "高",
    "assignee": "石楚",
    "status": "",
    "version": "v1.0",
    "related_modules": ["X3", "坐标转换"],
    "dependencies": [],
    "created_date": null
  }
]
```

### CSV格式

可以直接在Excel中打开，方便查看和编辑。

## 扩展和定制

### 添加自定义模块关键词

在 `RequirementsParser` 类中修改 `module_keywords` 列表：

```python
self.module_keywords = [
    'X3', 'X5', 'A01', '羽嘉', 'YJ',
    '你的模块名'
]
```

### 添加自定义优先级关键词

修改 `priority_keywords` 字典：

```python
self.priority_keywords = {
    '高': ['高', 'high', 'urgent', '你的关键词'],
    # ...
}
```

## 项目结构

```
nlp_requirements/
├── __init__.py              # 包初始化
├── requirements_parser.py   # 基础解析器
├── advanced_parser.py       # 高级NLP解析器
├── document_processor.py    # 文档处理器
├── main.py                  # 命令行入口
└── README.md                # 说明文档
```

## 下一步计划

- [ ] 支持更多文档格式（Excel、HTML等）
- [ ] 需求相似度分析
- [ ] 需求冲突检测
- [ ] 与Jira等项目管理工具集成
- [ ] Web界面
- [ ] 需求变更追踪

## 许可证

本项目仅用于学习目的。



