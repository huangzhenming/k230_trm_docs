#!/usr/bin/env python3
"""
Split K230_TRM.md into separate chapter files.
"""
import re
from pathlib import Path

def slugify(text):
    """Convert heading text to a safe filename."""
    # Remove leading numbers and dots (e.g., "1 Product Description" -> "Product Description")
    text = re.sub(r'^\d+\.?\s*', '', text)
    # Replace spaces and special chars with underscores
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'[-\s]+', '-', text)
    return text.lower()

def main():
    # 切换到项目根目录
    import os
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    os.chdir('..')

    src = Path('src/K230_TRM.md')
    out_dir = Path('src/chapters')
    out_dir.mkdir(exist_ok=True, parents=True)

    lines = src.read_text(encoding='utf-8').split('\n')

    # Find all h1 headings (lines starting with "# ")
    h1_lines = []
    for i, line in enumerate(lines):
        if line.startswith('# '):
            h1_lines.append(i)

    if not h1_lines:
        print("No h1 headings found!")
        return

    # First chunk: front matter (before first h1)
    if h1_lines[0] > 0:
        front_matter = '\n'.join(lines[:h1_lines[0]])
        (out_dir / '00-front-matter.md').write_text(front_matter, encoding='utf-8')
        print(f"Created 00-front-matter.md ({h1_lines[0]} lines)")

    # Each chapter: from one h1 to the next
    for idx, start in enumerate(h1_lines):
        end = h1_lines[idx + 1] if idx + 1 < len(h1_lines) else len(lines)
        chapter_lines = lines[start:end]

        # Extract chapter number and title from the first line
        first_line = chapter_lines[0]
        match = re.match(r'^# (\d+)\s+(.+)$', first_line)
        if match:
            num, title = match.groups()
            filename = f"{int(num):02d}-{slugify(title)}.md"
        else:
            filename = f"{idx:02d}-chapter.md"

        (out_dir / filename).write_text('\n'.join(chapter_lines), encoding='utf-8')
        print(f"Created {filename} ({len(chapter_lines)} lines)")

if __name__ == '__main__':
    main()