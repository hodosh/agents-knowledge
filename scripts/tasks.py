#!/usr/bin/env python3
"""Rebuild TASKS.md from open tasks in project READMEs (stdlib-only, 0 LLM tokens).

Usage:
  python3 scripts/tasks.py [KB_ROOT]
  # Defaults to $AGENT_KB, else current working directory.
"""
import os
import re
import sys

SKIP_DIRS = {'.git', '_wiki', '_inbox', '_tools', '_memory', 'sources', 'chats', 'node_modules'}
OPEN_HEADING_RE = re.compile(r'^###\s+(?:Open|Открытые\b.*)$', re.IGNORECASE)
ANY_HEADING_RE = re.compile(r'^#{1,3}\s+')
DONE_CHECKBOX_RE = re.compile(r'^-\s+\[[xX]\]\s+')
MD_LINK_RE = re.compile(r'(!?\[[^\]]*\]\()([^)]+)(\))')


def rebase_links(line, proj_dir):
    """Rewrite relative Markdown links from proj_dir/README.md so they resolve from KB root."""
    def repl(m):
        prefix, target, suffix = m.group(1), m.group(2).strip(), m.group(3)
        if not target or target.startswith(('#', '/', 'http://', 'https://', 'mailto:', 'tel:')):
            return m.group(0)
        path_part, sep, frag = target.partition('#')
        rebased = os.path.normpath(os.path.join(proj_dir, path_part)).replace(os.sep, '/')
        return f'{prefix}{rebased}{sep}{frag}{suffix}'
    return MD_LINK_RE.sub(repl, line)


def resolve_root(argv):
    if len(argv) > 1:
        return os.path.abspath(os.path.expanduser(argv[1]))
    env_root = os.environ.get('AGENT_KB')
    if env_root:
        return os.path.abspath(os.path.expanduser(env_root))
    return os.getcwd()


def find_project_readmes(kb_root):
    readmes = []
    for cur, dirs, files in os.walk(kb_root):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS and not d.startswith('.'))
        if cur == kb_root:
            continue
        if 'README.md' in files:
            rel = os.path.relpath(os.path.join(cur, 'README.md'), kb_root).replace(os.sep, '/')
            readmes.append(rel)
    return sorted(readmes)


def extract_open_tasks(path):
    lines = open(path, encoding='utf-8', errors='replace').read().splitlines()
    title = None
    for line in lines:
        if line.startswith('# '):
            title = line[2:].strip()
            break

    in_open = False
    raw = []
    for line in lines:
        if OPEN_HEADING_RE.match(line.strip()):
            in_open = True
            continue
        if in_open:
            if ANY_HEADING_RE.match(line):
                break
            raw.append(line)

    # Filter out completed checkboxes (and their indented sub-bullets)
    tasks = []
    skip_indented = False
    for line in raw:
        stripped = line.strip()
        if not stripped:
            continue
        is_top_bullet = line.startswith('- ') or line.startswith('* ')
        if is_top_bullet:
            if DONE_CHECKBOX_RE.match(line):
                skip_indented = True
                continue
            skip_indented = False
            tasks.append(line)
        elif line.startswith((' ', '\t')):
            if not skip_indented:
                tasks.append(line)
        else:
            skip_indented = False
    return title, tasks


def build_tasks_md(kb_root):
    sections = []
    for rel_readme in find_project_readmes(kb_root):
        full = os.path.join(kb_root, rel_readme)
        title, tasks = extract_open_tasks(full)
        if not tasks:
            continue
        proj_dir = os.path.dirname(rel_readme)
        proj_label = title or proj_dir
        rebased = [rebase_links(line, proj_dir) for line in tasks]
        sections.append(f'## [{proj_label}]({rel_readme})\n\n' + '\n'.join(rebased))

    header = '# Open tasks\n\nDerived from project READMEs. Edit tasks in their project README, then regenerate this file.\n'
    if not sections:
        return header + '\n_No open tasks._\n'
    return header + '\n' + '\n\n'.join(sections) + '\n'


def main():
    kb_root = resolve_root(sys.argv)
    if not os.path.isdir(kb_root):
        sys.exit(f'knowledge base directory not found: {kb_root}')
    content = build_tasks_md(kb_root)
    target = os.path.join(kb_root, 'TASKS.md')
    with open(target, 'w', encoding='utf-8') as fh:
        fh.write(content)
    count = content.count('\n## [')
    print(f'TASKS.md updated ({count} project(s) with open tasks)')


if __name__ == '__main__':
    main()
