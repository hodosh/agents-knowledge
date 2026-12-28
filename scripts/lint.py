#!/usr/bin/env python3
"""Deterministic knowledge base linter (stdlib-only, 0 LLM tokens).

Checks:
  1. Broken local Markdown links across all .md files
  2. _wiki/ pages missing from _wiki/index.md or missing a Sources section
  3. Potential unmasked secrets (tokens, private keys, JWTs, credential URLs)

Usage:
  python3 scripts/lint.py [KB_ROOT]
  # Defaults to $AGENT_KB, else current working directory.
"""
import os
import re
import sys
from urllib.parse import unquote

SKIP_DIRS = {'.git', 'node_modules', '__pycache__'}
LINK_RE = re.compile(r'!?\[[^\]]*\]\(([^)]+)\)')
FENCE_RE = re.compile(r'^\s*(`{3,}|~{3,})')
SOURCES_HEADING_RE = re.compile(r'^##\s+(?:Sources|Источники)\b', re.IGNORECASE | re.MULTILINE)

SECRET_PATTERNS = [
    ('api-token', re.compile(r'\b(?:gh[pousr]_[A-Za-z0-9]{20,}|glpat-[A-Za-z0-9_-]{15,}|sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16})\b')),
    ('jwt', re.compile(r'\beyJ[A-Za-z0-9_-]{15,}\.[A-Za-z0-9_-]{10,}(?:\.[A-Za-z0-9_-]{10,})?\b')),
    ('private-key', re.compile(r'-----BEGIN (?:[A-Z ]+ )?PRIVATE KEY-----')),
    ('bearer-header', re.compile(r'(?i)Authorization:\s*(?:Bearer|Basic)\s+(?!\*\*\*|<|\{|\$|YOUR_|REPLACE_)[A-Za-z0-9._~+/=-]{12,}')),
    ('url-credentials', re.compile(r'(?i)[a-z][a-z0-9+.-]*://[^/\s:@]+:(?!\*\*\*|<|\{|\$)[^/\s@]{4,}@')),
]


def resolve_root(argv):
    if len(argv) > 1:
        return os.path.abspath(os.path.expanduser(argv[1]))
    env_root = os.environ.get('AGENT_KB')
    if env_root:
        return os.path.abspath(os.path.expanduser(env_root))
    return os.getcwd()


def iter_markdown_files(kb_root):
    for cur, dirs, files in os.walk(kb_root):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS and not d.startswith('.'))
        for name in sorted(files):
            if name.endswith('.md'):
                yield os.path.join(cur, name)


def strip_fenced_code(lines):
    """Yield (1-based lineno, line) skipping fenced code blocks."""
    in_fence = False
    fence_char = ''
    for idx, line in enumerate(lines, 1):
        m = FENCE_RE.match(line)
        if m:
            ch = m.group(1)[0]
            if not in_fence:
                in_fence = True
                fence_char = ch
            elif ch == fence_char:
                in_fence = False
            continue
        if not in_fence:
            yield idx, line


def check_links(kb_root, md_path, lines):
    issues = []
    rel_file = os.path.relpath(md_path, kb_root).replace(os.sep, '/')
    base_dir = os.path.dirname(md_path)
    for lineno, line in strip_fenced_code(lines):
        # Ignore inline code spans when scanning links
        cleaned = re.sub(r'`[^`]*`', '', line)
        for m in LINK_RE.finditer(cleaned):
            raw_target = m.group(1).strip()
            if not raw_target or raw_target.startswith(('#', 'http://', 'https://', 'mailto:', 'tel:')):
                continue
            target = raw_target.split('#', 1)[0].split('?', 1)[0].strip()
            if not target or target.startswith('<'):
                continue
            target = unquote(target)
            resolved = os.path.normpath(os.path.join(base_dir, target))
            if not os.path.exists(resolved):
                issues.append(f'[broken-link] {rel_file}:{lineno} -> {raw_target}')
    return issues


def check_secrets(kb_root, md_path, lines):
    issues = []
    rel_file = os.path.relpath(md_path, kb_root).replace(os.sep, '/')
    for lineno, line in enumerate(lines, 1):
        for label, rx in SECRET_PATTERNS:
            if rx.search(line):
                issues.append(f'[possible-secret:{label}] {rel_file}:{lineno}')
                break
    return issues


def check_wiki(kb_root):
    issues = []
    wiki_dir = os.path.join(kb_root, '_wiki')
    if not os.path.isdir(wiki_dir):
        return issues
    index_path = os.path.join(wiki_dir, 'index.md')
    index_text = open(index_path, encoding='utf-8', errors='replace').read() if os.path.isfile(index_path) else ''
    if not os.path.isfile(index_path):
        issues.append('[wiki-index] _wiki/index.md is missing')

    for cur, dirs, files in os.walk(wiki_dir):
        dirs[:] = sorted(d for d in dirs if not d.startswith('.'))
        for name in sorted(files):
            if not name.endswith('.md'):
                continue
            full = os.path.join(cur, name)
            if full == index_path:
                continue
            rel_from_wiki = os.path.relpath(full, wiki_dir).replace(os.sep, '/')
            rel_from_kb = os.path.relpath(full, kb_root).replace(os.sep, '/')
            if rel_from_wiki not in index_text:
                issues.append(f'[wiki-unindexed] {rel_from_kb} is not linked from _wiki/index.md')
            text = open(full, encoding='utf-8', errors='replace').read()
            if not SOURCES_HEADING_RE.search(text):
                issues.append(f'[wiki-no-sources] {rel_from_kb} has no ## Sources section')
    return issues


def main():
    kb_root = resolve_root(sys.argv)
    if not os.path.isdir(kb_root):
        sys.exit(f'knowledge base directory not found: {kb_root}')

    issues = []
    files = list(iter_markdown_files(kb_root))
    for md_path in files:
        lines = open(md_path, encoding='utf-8', errors='replace').read().splitlines()
        issues.extend(check_links(kb_root, md_path, lines))
        issues.extend(check_secrets(kb_root, md_path, lines))
    issues.extend(check_wiki(kb_root))

    if issues:
        for item in issues:
            print(item)
        print(f'\nFound {len(issues)} issue(s) across {len(files)} Markdown file(s).')
        sys.exit(1)

    print(f'OK: {len(files)} Markdown file(s) checked, 0 issues.')


if __name__ == '__main__':
    main()
