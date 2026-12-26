# K230 TRM 构建指南

## 快速开始

```bash
# 构建 PDF（包含书签）
./build/build_pdf.sh

# 或指定输出文件名
./build/build_pdf.sh dist/K230_TRM_v0.3.1.pdf
```

## 项目结构

```
k230_trm_docs/
├── src/                    # 源文件
│   ├── K230_TRM.md        # 主 markdown 文件
│   └── chapters/          # 拆分的章节（自动生成）
├── build/                  # 构建工具
│   ├── build_pdf.sh       # 主构建脚本
│   ├── split_chapters.py  # 章节拆分脚本
│   ├── add_bookmark.py    # 书签添加脚本
│   ├── Dockerfile         # pandoc 环境
│   ├── Dockerfile.bookmark # PyMuPDF 环境
│   └── font-style.html    # 字体和表格样式
├── dist/                   # 构建输出（.gitignore）
├── docs/                   # 文档
├── pictures/               # 图片资源
└── .gitignore
```

## 构建流程

1. **拆分章节**：`build/split_chapters.py` 将 `src/K230_TRM.md` 拆分为 18 个章节文件（`src/chapters/` 目录）
2. **生成 HTML**：使用 Docker 中的 pandoc 将所有章节合并为 HTML
3. **转换 PDF**：使用 chromium 将 HTML 转换为 PDF
4. **添加书签**：使用 Docker 中的 PyMuPDF 为 PDF 添加侧边栏书签

## 依赖

- Docker（用于 pandoc 和 PyMuPDF）
- Chromium（用于 HTML → PDF 转换）
- Python 3（用于运行拆分脚本）

## 首次使用

需要先构建 Docker 镜像：

```bash
cd build
docker build -t k230-pandoc .
docker build -f Dockerfile.bookmark -t k230-bookmark .
```

## 注意事项

- 构建脚本会生成两个文件：`dist/<output>.pdf`（无书签）和 `dist/<output>_with_bookmarks.pdf`（有书签）
- 书签提取依赖 `src/K230_TRM.md` 中的标题格式（`# 1 Title`、`## 1.1 Subtitle` 等）
- 如果修改了标题格式，需要同步更新 `build/add_bookmark.py` 中的正则表达式
- `src/chapters/` 目录是自动生成的，不要手动编辑

## 发布（Release）

版本号只来自 git tag，格式必须为 `vX.X.X`。发布步骤：

1. 更新 `src/K230_TRM.md` 前言中的版本号、发布日期和修订历史
2. 打标签并推送：
   ```bash
   git tag vX.X.X
   git push origin main --tags
   ```
3. GitHub Actions 检测到 `v*.*.*` 标签后自动构建带书签的 PDF 并发布 GitHub
   Release，附件为 `K230_TRM_vX.X.X.pdf`

日常验证（不发布）：在 Actions 页面手动触发 "Build PDF"（workflow_dispatch），
只生成 PDF artifact，不发 Release。