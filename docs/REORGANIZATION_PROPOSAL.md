# 目录整理建议

## 当前问题

目录中有 15+ 个文件混在一起，包括：
- 源文件（markdown）
- 构建工具（Python/Shell/Docker）
- 生成的 PDF（3个，共 100MB+）
- 缓存文件
- 文档

## 建议的新结构

```
k230_trm_docs/
├── src/                          # 源文件
│   ├── K230_TRM.md              # 主 markdown 文件
│   └── chapters/                # 拆分的章节（可选，如果保留）
│
├── build/                       # 构建工具
│   ├── Dockerfile               # pandoc 环境
│   ├── Dockerfile.bookmark      # PyMuPDF 环境
│   ├── build_pdf.sh            # 主构建脚本
│   ├── split_chapters.py       # 章节拆分脚本
│   ├── add_bookmark.py         # 书签添加脚本
│   └── font-style.html         # 字体和表格样式
│
├── dist/                        # 构建输出（.gitignore）
│   ├── K230_TRM.pdf
│   └── K230_TRM_with_bookmarks.pdf
│
├── docs/                        # 文档
│   ├── README.md
│   └── BUILD_GUIDE.md
│
├── pictures/                    # 图片资源（保持原样）
│
├── .gitignore                   # 更新忽略规则
└── headings_cache.json          # 缓存文件（.gitignore）
```

## 需要做的改动

1. **创建新目录结构**
   - `src/` - 存放源 markdown
   - `build/` - 存放构建工具
   - `dist/` - 存放生成的 PDF（加入 .gitignore）
   - `docs/` - 存放文档

2. **移动文件**
   - `K230_TRM.md` → `src/`
   - 所有构建脚本和 Dockerfile → `build/`
   - `README.md` 和 `BUILD_GUIDE.md` → `docs/`
   - 所有 `.pdf` 文件 → `dist/`

3. **更新构建脚本**
   - 修改 `build_pdf.sh` 中的路径
   - 更新 `split_chapters.py` 中的路径

4. **更新 .gitignore**
   - 添加 `dist/` 目录
   - 添加 `*.pdf`（除了参考用的）
   - 添加 `headings_cache.json`

5. **保留参考文件**
   - `K230_Technical_Reference_Manual_V0.3.1_20241118.pdf` 可以保留在根目录作为参考，或移到 `docs/`

## 优点

- 清晰的职责分离
- 生成的文件不污染源码目录
- 更容易维护和理解项目结构
- 构建输出可以安全地加入 .gitignore

## 风险

- 需要更新构建脚本中的路径
- 需要更新文档中的示例命令
- 如果已经有 CI/CD 流程，可能需要更新

## 是否执行？

这个整理是可选的。当前结构虽然混乱但能用。如果你希望更整洁，我可以执行这个整理。