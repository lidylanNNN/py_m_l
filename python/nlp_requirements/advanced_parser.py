"""
高级需求解析器 - 使用NLP技术
基于spaCy和规则结合的方式，提供更智能的解析
"""

import re
from typing import Dict, List, Optional
from requirements_parser import RequirementsParser, Requirement

try:
    import spacy
    from spacy import displacy
    SPACY_AVAILABLE = True
except ImportError:
    SPACY_AVAILABLE = False
    print("警告: spaCy未安装，将使用基础解析器。安装命令: pip install spacy")


class AdvancedRequirementsParser(RequirementsParser):
    """高级需求解析器 - 使用NLP技术"""
    
    def __init__(self, use_nlp: bool = True):
        super().__init__()
        self.use_nlp = use_nlp and SPACY_AVAILABLE
        
        if self.use_nlp:
            try:
                # 加载中文模型（需要先下载: python -m spacy download zh_core_web_sm）
                self.nlp = spacy.load("zh_core_web_sm")
            except OSError:
                print("警告: 中文模型未找到，使用多语言模型")
                try:
                    self.nlp = spacy.load("xx_ent_wiki_sm")  # 多语言模型
                except OSError:
                    print("警告: spaCy模型未找到，将使用基础解析")
                    self.use_nlp = False
    
    def parse(self, text: str) -> List[Requirement]:
        """使用NLP增强的解析"""
        if self.use_nlp:
            return self._parse_with_nlp(text)
        else:
            return super().parse(text)
    
    def _parse_with_nlp(self, text: str) -> List[Requirement]:
        """使用NLP技术解析"""
        doc = self.nlp(text)
        
        # 使用基础解析器获取初始结果
        requirements = super().parse(text)
        
        # 使用NLP增强解析
        for req in requirements:
            # 使用NER识别实体
            req_doc = self.nlp(req.description)
            
            # 提取人名（可能是负责人）
            if not req.assignee:
                req.assignee = self._extract_person_names(req_doc)
            
            # 提取组织/模块名
            if not req.related_modules:
                req.related_modules = self._extract_org_names(req_doc)
            
            # 提取日期
            if not req.created_date:
                req.created_date = self._extract_dates_from_doc(req_doc)
            
            # 使用依存分析提取关键信息
            self._enhance_with_dependency_parsing(req, req_doc)
        
        return requirements
    
    def _extract_person_names(self, doc) -> str:
        """使用NER提取人名"""
        for ent in doc.ents:
            if ent.label_ == "PERSON":
                return ent.text
        return ""
    
    def _extract_org_names(self, doc) -> List[str]:
        """提取组织/机构名"""
        orgs = []
        for ent in doc.ents:
            if ent.label_ in ["ORG", "MISC"]:
                orgs.append(ent.text)
        return orgs
    
    def _extract_dates_from_doc(self, doc) -> Optional[str]:
        """从文档中提取日期"""
        for ent in doc.ents:
            if ent.label_ == "DATE":
                return ent.text
        return None
    
    def _enhance_with_dependency_parsing(self, req: Requirement, doc):
        """使用依存分析增强需求信息"""
        # 查找动作-对象关系
        for token in doc:
            # 如果找到"需要"、"要求"等动词，提取其宾语
            if token.lemma_ in ["需要", "要求", "实现", "开发"]:
                # 查找宾语
                for child in token.children:
                    if child.dep_ == "dobj":  # 直接宾语
                        if not req.title:
                            req.title = child.text
                        break
    
    def extract_requirements_relations(self, text: str) -> Dict:
        """提取需求之间的关系（依赖、冲突等）"""
        doc = self.nlp(text)
        
        relations = {
            'dependencies': [],  # 依赖关系
            'conflicts': [],  # 冲突关系
            'similar': []  # 相似需求
        }
        
        # 查找依赖关键词
        for sent in doc.sents:
            if any(word in sent.text for word in ["依赖", "基于", "需要先完成"]):
                # 提取依赖的需求编号
                req_ids = re.findall(r'REQ-\d+', sent.text)
                if req_ids:
                    relations['dependencies'].extend(req_ids)
        
        return relations
    
    def classify_requirement_type(self, requirement: Requirement) -> str:
        """分类需求类型（功能需求、性能需求、接口需求等）"""
        if not self.use_nlp:
            return self._classify_by_keywords(requirement)
        
        doc = self.nlp(requirement.description)
        
        # 功能需求关键词
        func_keywords = ["功能", "实现", "开发", "添加", "支持"]
        # 性能需求关键词
        perf_keywords = ["速度", "性能", "效率", "响应时间", "延迟"]
        # 接口需求关键词
        interface_keywords = ["接口", "API", "协议", "通信", "传输"]
        # 安全需求关键词
        security_keywords = ["安全", "加密", "权限", "认证"]
        
        text_lower = requirement.description.lower()
        
        if any(kw in text_lower for kw in interface_keywords):
            return "接口需求"
        elif any(kw in text_lower for kw in perf_keywords):
            return "性能需求"
        elif any(kw in text_lower for kw in security_keywords):
            return "安全需求"
        elif any(kw in text_lower for kw in func_keywords):
            return "功能需求"
        else:
            return "其他需求"
    
    def _classify_by_keywords(self, requirement: Requirement) -> str:
        """基于关键词的分类（不使用NLP）"""
        text_lower = requirement.description.lower()
        
        if "接口" in text_lower or "API" in text_lower:
            return "接口需求"
        elif "性能" in text_lower or "速度" in text_lower:
            return "性能需求"
        elif "功能" in text_lower or "实现" in text_lower:
            return "功能需求"
        else:
            return "其他需求"
    
    def generate_summary(self, requirements: List[Requirement]) -> Dict:
        """生成需求摘要统计"""
        summary = {
            'total': len(requirements),
            'by_priority': {},
            'by_status': {},
            'by_assignee': {},
            'by_type': {},
            'modules_mentioned': set()
        }
        
        for req in requirements:
            # 按优先级统计
            priority = req.priority or "未指定"
            summary['by_priority'][priority] = summary['by_priority'].get(priority, 0) + 1
            
            # 按状态统计
            status = req.status or "未指定"
            summary['by_status'][status] = summary['by_status'].get(status, 0) + 1
            
            # 按负责人统计
            assignee = req.assignee or "未分配"
            summary['by_assignee'][assignee] = summary['by_assignee'].get(assignee, 0) + 1
            
            # 按类型统计
            req_type = self.classify_requirement_type(req)
            summary['by_type'][req_type] = summary['by_type'].get(req_type, 0) + 1
            
            # 收集模块
            summary['modules_mentioned'].update(req.related_modules)
        
        summary['modules_mentioned'] = list(summary['modules_mentioned'])
        
        return summary


if __name__ == "__main__":
    # 测试高级解析器
    parser = AdvancedRequirementsParser(use_nlp=False)  # 先不使用NLP测试
    
    sample_text = """
    需求：REQ-001
    CJ02坐标转化需求：wgs84和cj02坐标系均需要输出，涉及修改传输dbc和转化工作。
    目前只能用开源代码转化，后续如果测绘局有专用插件，可能需要变更软件接入专用插件。
    负责人：石楚
    优先级：高
    版本：v1.0
    
    需求：REQ-002
    X3 PT0 80.15版本集成测试，新增飞标司显示需求（空速和磁航向）。
    负责人：石楚
    优先级：中
    """
    
    requirements = parser.parse(sample_text)
    
    print("=" * 60)
    print("解析结果：")
    print("=" * 60)
    
    for req in requirements:
        print(f"\n需求编号: {req.req_id}")
        print(f"标题: {req.title}")
        print(f"描述: {req.description[:100]}...")
        print(f"优先级: {req.priority}")
        print(f"负责人: {req.assignee}")
        print(f"相关模块: {req.related_modules}")
        print(f"需求类型: {parser.classify_requirement_type(req)}")
    
    # 生成摘要
    summary = parser.generate_summary(requirements)
    print("\n" + "=" * 60)
    print("需求摘要：")
    print("=" * 60)
    print(f"总需求数: {summary['total']}")
    print(f"按优先级: {summary['by_priority']}")
    print(f"按状态: {summary['by_status']}")
    print(f"按负责人: {summary['by_assignee']}")
    print(f"按类型: {summary['by_type']}")



