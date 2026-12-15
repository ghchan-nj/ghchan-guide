#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
build_guide.py - 说明文 Markdown -> HTML 构建脚本

用法:
    # 编程调用
    build('jzd01', r'D:\BaiduSyncdisk\ghchan_fwq\guide')

    # 命令行调用
    python build_guide.py jzd01 D:\BaiduSyncdisk\ghchan_fwq\guide

文件结构:
    {repo_root}/
    ├── build_guide.py              ← 本脚本
    ├── tool-guide-template.html    ← Jinja2 模板
    └── guides/                     ← 指南区 (dir_path)
        ├── {tool_id}.md            ← Markdown 源文件
        └── {tool_id}/
            ├── index.html          ← 生成的网页
            └── img/                ← 截图目录

依赖: jinja2, markdown (pip install jinja2 markdown)
"""
import sys
import os
import re
from jinja2 import Template
import markdown


def parse_frontmatter(text):
    """Parse YAML frontmatter (--- ... ---) from markdown text.
    Supports simple key: value and | block scalar for multi-line values.
    """
    match = re.match(r'^---\s*\n(.*?)\n---\s*\n(.*)', text, re.DOTALL)
    if not match:
        return {}, text
    fm_text = match.group(1)
    body = match.group(2)
    meta = {}
    lines = fm_text.split('\n')
    i = 0
    while i < len(lines):
        line = lines[i]
        if ':' in line:
            key, val = line.split(':', 1)
            key = key.strip()
            val = val.strip()
            if val == '|':
                # Block scalar: collect indented continuation lines
                block_lines = []
                i += 1
                while i < len(lines) and (lines[i].startswith('  ') or lines[i].strip() == ''):
                    block_lines.append(lines[i][2:] if lines[i].startswith('  ') else lines[i])
                    i += 1
                meta[key] = '\n'.join(block_lines).strip()
                continue
            else:
                meta[key] = val
        i += 1
    return meta, body


def split_sections(body):
    """Split markdown body into sections by ## headings.
    Returns list of (title, markdown_content)."""
    parts = re.split(r'^## ', body, flags=re.MULTILINE)
    sections = []
    for part in parts:
        if not part.strip():
            continue
        lines = part.split('\n', 1)
        title = lines[0].strip()
        content = lines[1] if len(lines) > 1 else ''
        sections.append((title, content))
    return sections


def preprocess_screenshots(text, img_dir):
    """Replace screenshot placeholders in markdown before HTML conversion.
    [截图：filename.png] -> <img src="{img_dir}/filename.png" class="screenshot">
    Uses relative paths since HTML and img/ live in the same directory.
    """
    if not img_dir:
        return text
    return re.sub(
        r'\[截图[：:]([^]]+)\]',
        lambda m: f'<img src="{img_dir}/{m.group(1)}" alt="{m.group(1)}" class="screenshot">',
        text
    )


def post_process(html):
    """Post-process HTML: add classes, handle placeholders."""
    # Add param-table class to tables
    html = html.replace('<table>', '<table class="param-table">')

    # Style blockquotes as tip boxes
    html = html.replace('<blockquote>', '<blockquote class="tip">')

    # External links open in new tab
    html = re.sub(
        r'<a href="(https?://[^"]+)">',
        r'<a href="\1" target="_blank" rel="noopener">',
        html
    )

    # FAQ question paragraphs: <p><strong>Q1. ...</strong> -> class="faq-item"
    html = re.sub(
        r'<p>(<strong>Q\d+[\.、].*?</strong>)',
        r'<p class="faq-item">\1',
        html
    )

    return html


def build(tool_id, dir_path):
    """Build HTML from markdown + template.

    Args:
        tool_id: 工具编号，如 'jzd01'，决定文件名和输出目录
        dir_path: 指南文件根目录，如 r'D:\\BaiduSyncdisk\\ghchan_fwq\\guide'

    文件结构:
        {dir_path}/{tool_id}.md        → 源文件
        {dir_path}/{tool_id}/index.html → 输出网页
        {dir_path}/{tool_id}/img/       → 截图目录
    """
    # Compute paths
    print(f'>> {tool_id} ')
    md_file = os.path.join(dir_path, f'{tool_id}.md')
    output_dir = os.path.join(dir_path, tool_id)
    os.makedirs(output_dir, exist_ok=True)
    img_dir_path = os.path.join(output_dir, 'img')
    os.makedirs(img_dir_path, exist_ok=True)
    output_file = os.path.join(output_dir, 'index.html')

    # Read markdown
    with open(md_file, 'r', encoding='utf-8') as f:
        md_text = f.read()

    # Read template (lives at repo root, next to this script)
    template_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tool-guide-template.html')
    with open(template_path, 'r', encoding='utf-8') as f:
        template_str = f.read()

    # Parse frontmatter
    meta, body = parse_frontmatter(md_text)
    img_dir = meta.get('img_dir', 'img')

    # Preprocess screenshot placeholders
    body = preprocess_screenshots(body, img_dir)

    # Split into sections
    raw_sections = split_sections(body)

    # Convert each section to HTML
    md_extensions = ['tables', 'fenced_code', 'nl2br']
    sections = []
    for title, content in raw_sections:
        html = markdown.markdown(content, extensions=md_extensions)
        html = post_process(html)
        sections.append({'title': title, 'html': html})

    # Convert update_summary markdown to HTML
    update_summary_md = meta.get('update_summary', '')
    update_summary_html = ''
    if update_summary_md:
        update_summary_html = markdown.markdown(update_summary_md, extensions=md_extensions)

    # Render template
    template = Template(template_str)
    result = template.render(
        tool_name=meta.get('tool_name', ''),
        toolset=meta.get('toolset', ''),
        toolbox_version=meta.get('toolbox_version', ''),
        version=meta.get('version', ''),
        badge=meta.get('badge', ''),
        update_summary=update_summary_html,
        sections=sections,
    )

    # Write output
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(result)

    print(f'输出完成: {output_file}')



if __name__ == '__main__':

    tool_id = 'cad_convert'
    dir_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'guides')
    build(tool_id, dir_path)
