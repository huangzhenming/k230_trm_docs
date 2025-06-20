import re
from typing import List, Tuple
import argparse
import fitz  # PyMuPDF
import os
import json


A4_HEIGHT = 279.4
A4_WIDTH = 215.9

def save_headings_to_json(headings, json_file):
    """将标题信息保存为 JSON 文件"""
    with open(json_file, "w", encoding="utf-8") as f:
        json.dump(headings, f, indent=4, ensure_ascii=False)
    print(f"搜索结果已保存到 JSON 文件: {json_file}")

def load_headings_from_json(json_file):
    """从 JSON 文件加载标题信息"""
    if os.path.exists(json_file):
        with open(json_file, "r", encoding="utf-8") as f:
            headings = json.load(f)
        print(f"从 JSON 文件加载搜索结果: {json_file}")
        return headings
    return None


def extract_headings_with_pages(pdf_path):
    """
    从 PDF 文件中提取标题及页码，基于标题的数字和点号模式。
    """
    headings = []
    doc = fitz.open(pdf_path)
    
    # 匹配标题的正则表达式
    patterns = {
        1: r"^\d{1,2}\s+.+",          # 一级标题，如 "1 Title"
        2: r"^\d{1,2}\.\d{1,2}\s+.+", # 二级标题，如 "1.1 Title"
        3: r"^\d{1,2}\.\d{1,2}\.\d{1,2}\s+.+", # 三级标题
        4: r"^\d{1,2}\.\d{1,2}\.\d{1,2}\.\d{1,2}\s+.+", # 四级标题
    }
    
    print(f"总共 {len(doc)} 页。")
    for page_number in range(len(doc)):
        print(f"正在处理第 {page_number + 1} 页...")
        if page_number < 4:
            continue
        page = doc[page_number]
        blocks = page.get_text("dict")["blocks"]

        for block in blocks:
            if "lines" not in block:  # 跳过非文本块
                continue
            for line in block["lines"]:
                for span in line["spans"]:
                    text = span["text"].strip()  # 文本内容
                    for level, pattern in patterns.items():
                        if re.match(pattern, text):  # 匹配标题格式
                            y_position = line["bbox"][1]  # 获取行的 y 坐标
                            headings.append((level, text, page_number + 1, y_position))
                            break  # 如果匹配到了某个级别，跳出循环
    return headings

def clean_and_fix_headings(headings):
    """
    清理和修复书签数据，修复层级跳跃问题，并移除无效标题。
    """
    cleaned_headings = []
    prev_level = 0  # 记录上一标题层级

    for level, text, page, y_position in headings:
        # 跳过无效标题（可以根据规则调整）
        if not text.strip() or ":" in text.strip():  
            continue

        # 修复层级跳跃问题
        if level > prev_level + 1:
            level = prev_level + 1

        cleaned_headings.append((level, text.strip(), page, y_position))
        prev_level = level

    return cleaned_headings

def add_bookmarks(pdf_path, output_path, headings):
    """
    根据提取的标题信息，为 PDF 文件添加书签。
    """
    doc = fitz.open(pdf_path)

    # 构造 TOC (Table of Contents)
    toc = []
    for heading in headings:
        toc.append([heading["level"], heading["text"], heading["page_num"], heading["y_position"]])

    # 设置书签（跳转至页面顶部）
    doc.set_toc(toc)
    doc.save(output_path)
    print("书签已生成并保存到:", output_path)



def extract_headings_from_markdown_file(markdown_name: str) -> List[Tuple[int, str, str]]:
    """
    从 Markdown 文件中提取标题及其对应的内容和目录级数。
    
    Parameters:
        markdown_name (str): Markdown 文件名。
    
    Returns:
        List[Tuple[int, str, str]]: 包含标题级别、标题文本和对应内容的列表，
                                    每个元组格式为 (level, heading, content)。
    """
    # 读取 Markdown 文件内容
    with open(markdown_name, "r", encoding="utf-8") as file:
        markdown_text = file.read()
    
    # 正则表达式匹配 Markdown 标题
    heading_pattern = re.compile(r"^(#+)\s+([\d\.]+)\s+(.*)$", re.MULTILINE)
    
    # 找到所有标题的位置
    headings = list(heading_pattern.finditer(markdown_text))
    result = []
    
    # 遍历标题，提取内容
    for i, heading_match in enumerate(headings):
        # 获取标题级别（以 # 的数量表示）
        level = len(heading_match.group(1))
        # 获取标题编号和文本
        heading_number = heading_match.group(2)
        heading_text = heading_match.group(3)
        start_pos = heading_match.end()
        
        # 确定内容的结束位置（下一个标题的开始位置）
        end_pos = headings[i + 1].start() if i + 1 < len(headings) else len(markdown_text)
        content = markdown_text[start_pos:end_pos].strip()
        
        # 将结果存入列表
        result.append(
            {
                "level": level,
                "text": f"{heading_number} {heading_text.strip()}"
            }
        )
        # result.append((level, f"{heading_number} {heading_text}", content))
    
    return result

import fitz  # PyMuPDF

def find_all_headings_loc_from_pdf(pdf_path: str, md_headings: list):
    """
    在 PDF 文件中批量搜索标题并返回对应的位置（页码和 y 坐标）。
    
    Parameters:
        pdf_path (str): PDF 文件路径。
        md_headings (list): 标题列表，格式如 ["16.6 Register Description", "17 Debug Interface", ...]
    
    Returns:
        list: 包含每个标题的结果列表，格式为
              [{"heading": "16.6 Register Description", "page": 45, "y_position": 123.45}, ...]
              如果某个标题未找到，则返回 {"heading": "title", "page": None, "y_position": None}
    """
    doc = fitz.open(pdf_path)
    results = []
    current_page = 0  # 初始化搜索起始页

    for i, md_heading in enumerate(md_headings):
        # if i > 30:
        #     break
        found = False  # 用于标记当前标题是否找到
        for page_number in range(current_page, len(doc)):
            page = doc[page_number]
            blocks = page.get_text("dict")["blocks"]

            for block in blocks:
                if "lines" not in block:
                    continue
                for line in block["lines"]:
                    for span in line["spans"]:
                        text = span["text"].strip()
                        # print(text)
                        if "5.1.3" in text:
                            pass
                        if md_heading["text"] == text:
                            y_position = line["bbox"][1]  # 行的顶部 y 坐标
                            results.append({
                                "level": md_heading["level"],
                                "text": md_heading["text"],
                                "page_num": page_number + 1,  # 页码从 1 开始
                                "y_position": y_position
                            })
                            print(f'{md_heading["level"]}:{md_heading["text"]}:{page_number}:{y_position}')
                            current_page = page_number  # 更新当前页为找到标题的页
                            found = True
                            break  # 找到后跳出最内层循环
                    if found:
                        break
                if found:
                    break
            if found:
                break

        if not found:  # 如果标题未找到
            print(f'错误：找不到{md_heading["level"]}:{md_heading["text"]}')

    return results



def main():
    # 创建命令行解析器
    parser = argparse.ArgumentParser(description="为 PDF 添加书签")
    parser.add_argument("-ipdf", "--input_pdf", default="K230_TRM.pdf", help="输入 PDF 文件路径")
    parser.add_argument("-imd", "--input_md", default="K230_TRM.md", help="输入 Markdown 文件路径")
    parser.add_argument("-o", "--output", default="K230_Technical_Reference_Manual_V0.3.1_20241118.pdf", help="输出 PDF 文件路径")
    parser.add_argument("-json", "--json_file", default="headings_cache.json", help="缓存 JSON 文件路径")
    args = parser.parse_args()

    # 调用提取、清理和添加书签函数
    pdf_path = args.input_pdf
    md_path = args.input_md
    output_pdf_path = args.output
    json_file = args.json_file

    md_headings = extract_headings_from_markdown_file(md_path)
    for md_heading in md_headings:
        print(f'{md_heading["level"]} {md_heading["text"]}')

    # 尝试从 JSON 文件加载搜索结果
    # pdf_headings = load_headings_from_json(json_file)
    pdf_headings = None

    if pdf_headings is None:
        print("未找到 JSON 文件，开始搜索 PDF...")
        # 搜索 PDF 标题位置
        pdf_headings = find_all_headings_loc_from_pdf(pdf_path, md_headings)
        # 将搜索结果保存到 JSON 文件
        save_headings_to_json(pdf_headings, json_file)
        
    # headings = find_all_headings_loc_from_pdf(pdf_path, md_headings)
    # headings = extract_headings_with_pages(pdf_path)
    # fixed_headings = clean_and_fix_headings(headings)
    add_bookmarks(pdf_path, output_pdf_path, pdf_headings)

if __name__ == "__main__":
    main()