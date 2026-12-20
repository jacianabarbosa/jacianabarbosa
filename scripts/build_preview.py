#!/usr/bin/env python3
"""Offline preview for this README's small Markdown subset.

Supports raw HTML blocks, headings, paragraphs, links, bold and emphasis.
This is not a general Markdown renderer or a GitHub sanitization emulator.
"""
import html
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent


def inline(text):
    text = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', text)
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    return re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)', r'<em>\1</em>', text)


def render():
    text = (ROOT / 'README.md').read_text(encoding='utf-8')
    text = re.sub(r'<!--.*?-->', '', text, flags=re.S)
    blocks = []
    for block in re.split(r'\n\s*\n', text.strip()):
        if block.startswith('<'):
            blocks.append(block)
        elif match := re.match(r'^(#{1,6}) (.+)$', block):
            level, label = len(match[1]), match[2]
            slug = re.sub(r'[^\w -]', '', label.lower()).replace(' ', '-')
            blocks.append(f'<h{level} id="{html.escape(slug)}">{inline(label)}</h{level}>')
        else:
            blocks.append('<p>' + inline(block) + '</p>')
    body = '\n\n'.join(blocks)
    body = re.sub(r'((?:src|srcset)="assets/)', lambda m: m[0].replace('assets/', '../assets/'), body)
    template = (ROOT / 'preview/template.html').read_text(encoding='utf-8')
    return template.replace('<!-- README_CONTENT -->', body)


if __name__ == '__main__':
    (ROOT / 'preview/index.html').write_text(render(), encoding='utf-8')
    print('wrote preview/index.html from README.md')
