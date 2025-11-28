"""
需求文档智能解析器
支持从需求文档中提取：需求编号、需求描述、优先级、负责人、状态等
"""

import re
from typing import Dict, List, Optional
from dataclasses import dataclass
from datetime import datetime


@dataclass
class Requirement:
    """需求数据类"""
    req_id: Optional[str] = None  # 需求编号
    title: str = ""  # 需求标题
    description: str = ""  # 需求描述
    priority: str = ""  # 优先级（高/中/低）
    assignee: str = ""  # 负责人
    status: str = ""  # 状态（待开发/开发中/已完成）
    version: str = ""  # 版本号
    related_modules: List[str] = None  # 相关模块
    dependencies: List[str] = None  # 依赖项
    created_date: Optional[str] = None  # 创建日期
    
    def __post_init__(self):
        if self.related_modules is None:
            self.related_modules = []
        if self.dependencies is None:
            self.dependencies = []


class RequirementsParser:
    """需求文档解析器"""
    
    def __init__(self):
        # 常见需求编号模式
        self.req_id_patterns = [
            r'REQ-\d+',  # REQ-001
            r'需求[：:]\s*([A-Z0-9-]+)',  # 需求：REQ-001
            r'\[([A-Z0-9-]+)\]',  # [REQ-001]
        ]
        
        # 优先级关键词
        self.priority_keywords = {
            '高': ['高', 'high', 'urgent', '紧急', 'critical', 'P0', 'P1'],
            '中': ['中', 'medium', 'normal', '普通', 'P2'],
            '低': ['低', 'low', 'nice-to-have', '可选', 'P3']
        }
        
        # 状态关键词
        self.status_keywords = {
            '待开发': ['待开发', '待实现', '待处理', 'pending', 'todo'],
            '开发中': ['开发中', '进行中', 'in progress', 'doing'],
            '已完成': ['已完成', '完成', 'done', 'finished', 'closed']
        }
        
        # 常见模块名称（根据你的项目定制）
        self.module_keywords = [
            'X3', 'X5', 'A01', '羽嘉', 'YJ',
            '算法', '控制律', '导航', 'BMS', 'FCU',
            '坐标转换', '温度校验', '告警', '接口'
        ]
    
    def parse(self, text: str) -> List[Requirement]:
        """
        解析需求文档文本，返回需求列表
        
        Args:
            text: 需求文档文本
            
        Returns:
            需求对象列表
        """
        requirements = []
        
        # 按段落分割（假设每个需求是一个段落或章节）
        sections = self._split_into_sections(text)
        
        for section in sections:
            req = self._parse_section(section)
            if req.title or req.description:
                requirements.append(req)
        
        return requirements
    
    def _split_into_sections(self, text: str) -> List[str]:
        """将文本分割成需求段落"""
        # 方法1：按编号分割
        sections = re.split(r'\n\s*(?:需求|REQ|第[一二三四五六七八九十\d]+[、.])\s*', text, flags=re.IGNORECASE)
        
        # 方法2：按空行分割（如果方法1没有找到）
        if len(sections) <= 1:
            sections = re.split(r'\n\s*\n+', text)
        
        return [s.strip() for s in sections if s.strip()]
    
    def _parse_section(self, section: str) -> Requirement:
        """解析单个需求段落"""
        req = Requirement()
        
        # 提取需求编号
        req.req_id = self._extract_req_id(section)
        
        # 提取标题（通常是第一行或编号后的内容）
        req.title = self._extract_title(section)
        
        # 提取描述（整个段落或标题后的内容）
        req.description = self._extract_description(section, req.title)
        
        # 提取优先级
        req.priority = self._extract_priority(section)
        
        # 提取负责人（常见格式：负责人：xxx 或 负责：xxx）
        req.assignee = self._extract_assignee(section)
        
        # 提取状态
        req.status = self._extract_status(section)
        
        # 提取版本号
        req.version = self._extract_version(section)
        
        # 提取相关模块
        req.related_modules = self._extract_modules(section)
        
        # 提取依赖项
        req.dependencies = self._extract_dependencies(section)
        
        # 提取日期
        req.created_date = self._extract_date(section)
        
        return req
    
    def _extract_req_id(self, text: str) -> Optional[str]:
        """提取需求编号"""
        for pattern in self.req_id_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1) if match.groups() else match.group(0)
        return None
    
    def _extract_title(self, text: str) -> str:
        """提取需求标题（通常是第一行或编号后的第一句话）"""
        lines = text.split('\n')
        for line in lines[:3]:  # 检查前3行
            line = line.strip()
            if line and len(line) < 100:  # 标题通常较短
                # 移除编号前缀
                line = re.sub(r'^[^\u4e00-\u9fa5a-zA-Z]+', '', line)
                if line:
                    return line
        return ""
    
    def _extract_description(self, text: str, title: str) -> str:
        """提取需求描述"""
        # 移除标题行
        if title:
            text = text.replace(title, '', 1)
        
        # 移除编号
        text = re.sub(r'REQ-\d+[：:]\s*', '', text, flags=re.IGNORECASE)
        
        # 清理多余空白
        text = re.sub(r'\s+', ' ', text).strip()
        
        return text
    
    def _extract_priority(self, text: str) -> str:
        """提取优先级"""
        text_lower = text.lower()
        for priority, keywords in self.priority_keywords.items():
            for keyword in keywords:
                if keyword.lower() in text_lower:
                    return priority
        return ""
    
    def _extract_assignee(self, text: str) -> str:
        """提取负责人"""
        patterns = [
            r'负责人[：:]\s*([^\n，,。]+)',
            r'负责[：:]\s*([^\n，,。]+)',
            r'assignee[：:]\s*([^\n，,。]+)',
            r'@(\w+)',  # @石楚
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1).strip()
        
        return ""
    
    def _extract_status(self, text: str) -> str:
        """提取状态"""
        text_lower = text.lower()
        for status, keywords in self.status_keywords.items():
            for keyword in keywords:
                if keyword.lower() in text_lower:
                    return status
        return ""
    
    def _extract_version(self, text: str) -> str:
        """提取版本号"""
        patterns = [
            r'版本[：:]\s*([\d.]+)',
            r'version[：:]\s*([\d.]+)',
            r'v([\d.]+)',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1)
        
        return ""
    
    def _extract_modules(self, text: str) -> List[str]:
        """提取相关模块"""
        modules = []
        for module in self.module_keywords:
            if module in text:
                modules.append(module)
        return modules
    
    def _extract_dependencies(self, text: str) -> List[str]:
        """提取依赖项"""
        dependencies = []
        
        # 查找"依赖"、"基于"等关键词
        patterns = [
            r'依赖[：:]\s*([^\n，,。]+)',
            r'基于[：:]\s*([^\n，,。]+)',
            r'dependency[：:]\s*([^\n，,。]+)',
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            for match in matches:
                deps = [d.strip() for d in re.split(r'[，,、]', match)]
                dependencies.extend(deps)
        
        return list(set(dependencies))  # 去重
    
    def _extract_date(self, text: str) -> Optional[str]:
        """提取日期"""
        patterns = [
            r'(\d{4}[-/]\d{1,2}[-/]\d{1,2})',  # 2024-11-19
            r'(\d{4}年\d{1,2}月\d{1,2}日)',  # 2024年11月19日
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text)
            if match:
                return match.group(1)
        
        return None
    
    def to_dict(self, requirement: Requirement) -> Dict:
        """将需求对象转换为字典"""
        return {
            'req_id': requirement.req_id,
            'title': requirement.title,
            'description': requirement.description,
            'priority': requirement.priority,
            'assignee': requirement.assignee,
            'status': requirement.status,
            'version': requirement.version,
            'related_modules': requirement.related_modules,
            'dependencies': requirement.dependencies,
            'created_date': requirement.created_date
        }
    
    def export_json(self, requirements: List[Requirement]) -> str:
        """导出为JSON格式"""
        import json
        data = [self.to_dict(req) for req in requirements]
        return json.dumps(data, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    # 测试示例
    parser = RequirementsParser()
    
    sample_text = """
    需求：REQ-001
    CJ02坐标转化需求：wgs84和cj02坐标系均需要输出，涉及修改传输dbc和转化工作。
    目前只能用开源代码转化，后续如果测绘局有专用插件，可能需要变更软件接入专用插件。
    负责人：石楚
    优先级：高
    版本：v1.0
    相关模块：X3, 坐标转换
    """
    
    requirements = parser.parse(sample_text)
    for req in requirements:
        print(f"需求编号: {req.req_id}")
        print(f"标题: {req.title}")
        print(f"描述: {req.description}")
        print(f"优先级: {req.priority}")
        print(f"负责人: {req.assignee}")
        print(f"相关模块: {req.related_modules}")
        print("-" * 50)



