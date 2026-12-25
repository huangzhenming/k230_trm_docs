# K230 TRM 构建指南

## 快速开始

```bash
# 构建 PDF（包含书签）
./build_pdf.sh

# 或指定输出文件名
./build_pdf.sh K230_TRM_v0.3.1.pdf
```

## 构建流程

1. **拆分章节**：`split_chapters.py` 将 `K230_TRM.md` 拆分为 18 个章节文件（`chapters/` 目录）
2. **生成 HTML**：使用 Docker 中的 pandoc 将所有章节合并为 HTML（带 TOC）
3. **转换 PDF**：使用 chromium 将 HTML 转换为 PDF
4. **添加书签**：使用 Docker 中的 PyMuPDF 为 PDF 添加侧边栏书签

## 依赖

- Docker（用于 pandoc 和 PyMuPDF）
- Chromium（用于 HTML → PDF 转换）
- Python 3（用于运行拆分脚本）

## 文件说明

- `K230_TRM.md` - 原始单文件 markdown（保留用于书签提取）
- `chapters/` - 拆分后的章节文件
- `Dockerfile` - pandoc + 中文字体环境
- `Dockerfile.bookmark` - PyMuPDF 书签工具环境
- `split_chapters.py` - 章节拆分脚本
- `build_pdf.sh` - 一键构建脚本
- `add_bookmark.py` - 书签添加脚本（从 markdown 提取标题，在 PDF 中定位）

## 已知问题

1. **图片路径**：部分图片路径有转换残留（如 `DDR$&P1.png`），已在 `K230_TRM.md` 中修复
2. **缺失图片**：`Host-Controller-Setup-Sequence.jpeg` 文件缺失，已注释
3. **锚点重复**：部分章节名重复，pandoc 会警告但不影响生成

## 注意事项

- 构建脚本会生成两个文件：`<output>.pdf`（无书签）和 `<output>_with_bookmarks.pdf`（有书签）
- 书签提取依赖 `K230_TRM.md` 中的标题格式（`# 1 Title`、`## 1.1 Subtitle` 等）
- 如果修改了标题格式，需要同步更新 `add_bookmark.py` 中的正则表达式