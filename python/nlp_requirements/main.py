"""
需求文档智能解析系统 - 主程序
提供命令行接口和简单GUI
"""

import argparse
import sys
from pathlib import Path
from requirements_parser import RequirementsParser
from advanced_parser import AdvancedRequirementsParser
from document_processor import DocumentProcessor


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='需求文档智能解析系统')
    parser.add_argument('input', help='输入文件或目录路径')
    parser.add_argument('-o', '--output', help='输出文件路径（JSON或CSV）')
    parser.add_argument('-f', '--format', choices=['json', 'csv'], default='json', 
                       help='输出格式')
    parser.add_argument('--advanced', action='store_true', 
                       help='使用高级NLP解析器（需要spaCy）')
    parser.add_argument('--summary', action='store_true', 
                       help='显示需求摘要统计')
    
    args = parser.parse_args()
    
    # 选择解析器
    if args.advanced:
        req_parser = AdvancedRequirementsParser(use_nlp=True)
    else:
        req_parser = RequirementsParser()
    
    # 创建文档处理器
    doc_processor = DocumentProcessor(parser=req_parser)
    
    # 处理输入
    input_path = Path(args.input)
    
    if input_path.is_file():
        # 处理单个文件
        print(f"正在解析文件: {input_path}")
        requirements = doc_processor.process_file(str(input_path))
    elif input_path.is_dir():
        # 处理目录
        print(f"正在解析目录: {input_path}")
        requirements = doc_processor.process_directory(str(input_path))
    else:
        print(f"错误: 路径不存在: {input_path}")
        sys.exit(1)
    
    print(f"\n解析完成，共找到 {len(requirements)} 个需求\n")
    
    # 显示结果
    for i, req in enumerate(requirements, 1):
        print(f"{i}. 需求编号: {req.req_id or '未指定'}")
        print(f"   标题: {req.title or '未指定'}")
        print(f"   负责人: {req.assignee or '未分配'}")
        print(f"   优先级: {req.priority or '未指定'}")
        print(f"   状态: {req.status or '未指定'}")
        if req.related_modules:
            print(f"   相关模块: {', '.join(req.related_modules)}")
        print()
    
    # 显示摘要（如果使用高级解析器）
    if args.summary and isinstance(req_parser, AdvancedRequirementsParser):
        summary = req_parser.generate_summary(requirements)
        print("=" * 60)
        print("需求摘要统计：")
        print("=" * 60)
        print(f"总需求数: {summary['total']}")
        print(f"按优先级分布: {summary['by_priority']}")
        print(f"按状态分布: {summary['by_status']}")
        print(f"按负责人分布: {summary['by_assignee']}")
        print(f"按类型分布: {summary['by_type']}")
        print(f"涉及模块: {', '.join(summary['modules_mentioned'])}")
        print()
    
    # 导出结果
    if args.output:
        output_path = Path(args.output)
        if args.format == 'json':
            doc_processor.export_to_json(requirements, str(output_path))
        else:
            doc_processor.export_to_csv(requirements, str(output_path))
        print(f"结果已导出到: {output_path}")
    else:
        # 默认导出
        default_output = "requirements_output.json" if args.format == 'json' else "requirements_output.csv"
        if args.format == 'json':
            doc_processor.export_to_json(requirements, default_output)
        else:
            doc_processor.export_to_csv(requirements, default_output)
        print(f"结果已导出到: {default_output}")


if __name__ == "__main__":
    main()



