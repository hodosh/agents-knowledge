# agents-knowledge

An agent skill for turning source material into a maintained Markdown knowledge base. Use it to keep project decisions, working rules, tasks, and artifacts in one place, then compile reusable knowledge across projects into a linked wiki.

## Install

Install with the community skills CLI (works with Codex, Claude Code, OpenCode, Kimi Code, Antigravity, and other agents that read `~/.agents/skills`):

```sh
npx skills add hodosh/agents-knowledge
```

Or clone manually and copy into your agent's skills directory:

```sh
git clone https://github.com/hodosh/agents-knowledge.git
```

```sh
# Universal (~/.agents/skills — Codex, OpenCode, Kimi Code, Antigravity)
mkdir -p ~/.agents/skills
cp -R agents-knowledge ~/.agents/skills/
```

```sh
# Claude Code
mkdir -p ~/.claude/skills
cp -R agents-knowledge ~/.claude/skills/
```

The installed directory should contain [SKILL.md](SKILL.md), [references/](references/), and [scripts/](scripts/). Use a fresh destination for the first install. To update, replace the installed copy with the new version after preserving any local edits.

## First use

1. Ask your agent to **use agents-knowledge to initialize a Markdown knowledge base** and give it a directory you control.
2. Give it a source, such as a meeting note or a Markdown chat export. Ask it to **ingest the source for the named project**.
3. Ask it **what the project decided and which tasks remain open**. The answer should link to the relevant records and their sources.
4. Ask it to **lint the wiki** to find broken links, missing evidence, and conflicting claims.

Read the [worked example](examples/ingest.md) for a source, the resulting records, and a later correction. The skill needs an agent with filesystem access to your knowledge base. It uses Markdown files and requires no separate server or database.

## Zero-token helper scripts

Two standard-library Python scripts handle repetitive maintenance without spending model tokens:

```sh
# Rebuild TASKS.md from open tasks across all project READMEs
python3 scripts/tasks.py /path/to/kb

# Check broken local links, unindexed/sourceless _wiki/ pages, and possible unmasked secrets
python3 scripts/lint.py /path/to/kb
```

Both scripts accept `KB_ROOT` as an argument or read `$AGENT_KB` (defaulting to the current directory).

## Sandboxed and multi-agent workflows

- **Switching agents mid-task:** When switching between different coding agents (for example, hitting a rate limit or moving across tools), record a short **Verified / Blocked by / Next** handoff under the open task so the next agent resumes in seconds without re-reading raw transcripts.
- **Sandboxed agents:** If you run agents inside OS sandboxes or containers without write access to your knowledge base, keep the knowledge base and any periodic Git sync on the host outside the sandbox, and mount or read only what each session needs.

## Inspiration

Inspired by Andrej Karpathy’s [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f), which describes an agent maintaining an interlinked wiki from source material. This skill applies the pattern to project records and knowledge that spans projects.

The handoff guidance draws on [Cline Memory Bank](https://docs.cline.bot/best-practices/memory-bank). The shared wiki guidance draws on [ToolboxMD’s project-first workflow](https://github.com/toolboxmd/karpathy-wiki#what-it-does).

[Apache License 2.0](LICENSE)
