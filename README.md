# agents-knowledge

An agent skill for turning source material into a maintained Markdown knowledge base. Use it to keep project decisions, working rules, tasks, and artifacts in one place, then compile reusable knowledge across projects into a linked wiki.

## Install

Clone this repository and copy the `agents-knowledge` directory into a skills directory supported by your agent. For example, to install it for the current user in Codex or Claude Code, run the corresponding command from the directory that contains the clone:

```sh
git clone https://github.com/hodosh/agents-knowledge.git
```

```sh
# Codex
mkdir -p ~/.agents/skills
cp -R agents-knowledge ~/.agents/skills/
```

```sh
# Claude Code
mkdir -p ~/.claude/skills
cp -R agents-knowledge ~/.claude/skills/
```

The installed directory should contain [SKILL.md](SKILL.md) and [references/](references/). Use a fresh destination for the first install. To update, replace the installed copy with the new version after preserving any local edits.

## First use

1. Ask your agent to **use agents-knowledge to initialize a Markdown knowledge base** and give it a directory you control.
2. Give it a source, such as a meeting note or a Markdown chat export. Ask it to **ingest the source for the named project**.
3. Ask it **what the project decided and which tasks remain open**. The answer should link to the relevant records and their sources.
4. Ask it to **lint the wiki** to find broken links, missing evidence, and conflicting claims.

Read the [worked example](examples/ingest.md) for a source, the resulting records, and a later correction. The skill needs an agent with filesystem access to your knowledge base. It uses Markdown files and requires no separate server or database.

## Inspiration

Inspired by Andrej Karpathy’s [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f), which describes an agent maintaining an interlinked wiki from source material. This skill applies the pattern to project records and knowledge that spans projects.

The handoff guidance draws on [Cline Memory Bank](https://docs.cline.bot/best-practices/memory-bank). The shared wiki guidance draws on [ToolboxMD’s project-first workflow](https://github.com/toolboxmd/karpathy-wiki#what-it-does).

[Apache License 2.0](LICENSE)
