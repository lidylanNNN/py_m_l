"""
文档处理器 - 支持多种文档格式
支持：.txt, .md, .docx, .pdf等格式的需求文档解析
"""

import os
from pathlib import Path
from typing import List, Optional
from requirements_parser import RequirementsParser, Requirement


class DocumentProcessor:
    """文档处理器 - 支持多种格式"""
    
    def __init__(self, parser: Optional[RequirementsParser] = None):
        self.parser = parser or RequirementsParser()
    
    def process_file(self, file_path: str) -> List[Requirement]:
        """
        处理需求文档文件
        
        Args:
            file_path: 文件路径
            
        Returns:
            需求列表
        """
        file_path = Path(file_path)
        
        if not file_path.exists():
            raise FileNotFoundError(f"文件不存在: {file_path}")
        
        # 根据文件扩展名选择处理方法
        suffix = file_path.suffix.lower()
        
        if suffix == '.txt':
            text = self._read_txt(file_path)
        elif suffix == '.md':
            text = self._read_markdown(file_path)
        elif suffix == '.docx':
            text = self._read_docx(file_path)
        elif suffix == '.pdf':
            text = self._read_pdf(file_path)
        else:
            raise ValueError(f"不支持的文件格式: {suffix}")
        
        # 使用解析器解析文本
        return self.parser.parse(text)
    
    def _read_txt(self, file_path: Path) -> str:
        """读取TXT文件"""
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    
    def _read_markdown(self, file_path: Path) -> str:
        """读取Markdown文件"""
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    
    def _read_docx(self, file_path: Path) -> str:
        """读取DOCX文件（需要python-docx库）"""
        try:
            from docx import Document
            doc = Document(file_path)
            text = '\n'.join([paragraph.text for paragraph in doc.paragraphs])
            return text
        except ImportError:
            raise ImportError("需要安装python-docx: pip install python-docx")
    
    def _read_pdf(self, file_path: Path) -> str:
        """读取PDF文件（需要PyPDF2或pdfplumber库）"""
        try:
            import pdfplumber
            text = ""
            with pdfplumber.open(file_path) as pdf:
                for page in pdf.pages:
                    text += page.extract_text() + "\n"
            return text
        except ImportError:
            try:
                import PyPDF2
                text = ""
                with open(file_path, 'rb') as f:
                    pdf_reader = PyPDF2.PdfReader(f)
                    for page in pdf_reader.pages:
                        text += page.extract_text() + "\n"
                return text
            except ImportError:
                raise ImportError("需要安装pdfplumber或PyPDF2: pip install pdfplumber")
    
    def process_directory(self, dir_path: str, pattern: str = "*.txt") -> List[Requirement]:
        """
        批量处理目录中的文档
        
        Args:
            dir_path: 目录路径
            pattern: 文件匹配模式（如 "*.txt", "*.md"）
            
        Returns:
            所有需求列表
        """
        dir_path = Path(dir_path)
        all_requirements = []
        
        for file_path in dir_path.glob(pattern):
            try:
                requirements = self.process_file(file_path)
                # 添加来源文件信息
                for req in requirements:
                    if not hasattr(req, 'source_file'):
                        req.source_file = str(file_path)
                all_requirements.extend(requirements)
            except Exception as e:
                print(f"处理文件 {file_path} 时出错: {e}")
        
        return all_requirements
    
    def export_to_json(self, requirements: List[Requirement], output_path: str):
        """导出需求到JSON文件"""
        import json
        data = [self.parser.to_dict(req) for req in requirements]
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def export_to_csv(self, requirements: List[Requirement], output_path: str):
        """导出需求到CSV文件"""
        import csv
        
        with open(output_path, 'w', newline='', encoding='utf-8-sig') as f:
            writer = csv.DictWriter(f, fieldnames=[
                'req_id', 'title', 'description', 'priority', 
                'assignee', 'status', 'version', 'related_modules', 
                'dependencies', 'created_date'
            ])
            writer.writeheader()
            
            for req in requirements:
                row = self.parser.to_dict(req)
                # 将列表转换为字符串
                row['related_modules'] = ', '.join(row['related_modules'])
                row['dependencies'] = ', '.join(row['dependencies'])
                writer.writerow(row)


if __name__ == "__main__":
    # 测试文档处理器
    processor = DocumentProcessor()
    
    # 创建示例需求文档
    sample_doc = """
    需求文档 - 飞行控制系统
    
    需求：REQ-001
    CJ02坐标转化需求：wgs84和cj02坐标系均需要输出，涉及修改传输dbc和转化工作。
    目前只能用开源代码转化，后续如果测绘局有专用插件，可能需要变更软件接入专用插件。
    负责人：石楚
    优先级：高
    版本：v1.0
    相关模块：X3, 坐标转换
    
    需求：REQ-002
    X3 PT0 80.15版本集成测试，新增飞标司显示需求（空速和磁航向）。
    负责人：石楚
    优先级：中
    版本：v80.15
    相关模块：X3, 显示
    
    需求：REQ-003
    X3 PT2-0 90.8版本修改集成，匹配DBCV510版本输入和输出。
    负责人：石楚
    优先级：高
    版本：v90.8
    相关模块：X3, 接口
    """
    
    # 保存为临时文件测试
    test_file = Path("test_requirements.txt")
    with open(test_file, 'w', encoding='utf-8') as f:
        f.write(sample_doc)
    
    try:
        requirements = processor.process_file(str(test_file))
        
        print(f"解析到 {len(requirements)} 个需求：\n")
        for req in requirements:
            print(f"需求编号: {req.req_id}")
            print(f"标题: {req.title}")
            print(f"负责人: {req.assignee}")
            print(f"优先级: {req.priority}")
            print("-" * 40)
        
        # 导出JSON
        processor.export_to_json(requirements, "requirements_output.json")
        print("\n已导出到 requirements_output.json")
        
        # 导出CSV
        processor.export_to_csv(requirements, "requirements_output.csv")
        print("已导出到 requirements_output.csv")
        
    finally:
        # 清理测试文件
        if test_file.exists():
            test_file.unlink()



