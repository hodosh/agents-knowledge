# Markdown knowledge base layout

Use this layout for a fresh base. For an established base, match its equivalent directories, filenames, headings, and links.

```text
README.md                              # Project directory
TASKS.md                               # Open tasks derived from project READMEs
log.md                                 # Dated ingest and maintenance events
projects/
  <project>/
    README.md                          # Authoritative project record
    sources/                           # Approved local evidence
_wiki/
  index.md                             # Wiki page directory
  entities/
  concepts/
  reference/
```

Initialize the root README with a Projects heading, `TASKS.md` with an Open tasks heading, `log.md` with a Knowledge base log heading, and `_wiki/index.md` with a Wiki index heading. Add a relative link from the root README when creating a project.

## Project README

```markdown
# Project name

## Overview

## Decisions

## Working rules

## Tasks

### Open

### Done

## Artifacts

## Access

## Sources
```

Use a short dated entry for each decision or working rule. Keep accepted status, the reason, and the source on the same entry. Mark previous decisions as superseded when you record their replacements.

Use `## Access` (optional, when a project uses external credentials) to record **pointers, never secret values** — where each credential lives (env var, secret manager, or local file path) and how to rotate it:

```markdown
## Access

| System | Where the credential lives | How to rotate |
|---|---|---|
| Staging API | `STAGING_API_KEY` in local secret store | Reissue in admin UI and revoke old key |
```

Use a checkbox for each task (`- [ ]` open, `- [x]` completed). Include its source when available and add the completion date when moving it to Done. In `TASKS.md`, list only open tasks, grouped by project, and link back to the project READMEs. Update the aggregate from the project records so closed tasks drop out and unaffected projects stay represented.

For a handoff, add short notes under the existing task. Use **Verified** for the most recent checked result, **Blocked by** when a dependency prevents progress, and **Next** for the concrete action. Include the available fields and update them in place as work progresses.

Store approved local notes and exports in `sources/`. Name files `YYYY-MM-DD-short-title.md` when the source date is known. Link each item from Sources. Keep chat exports in the existing `chats/` folder if the base already uses one.

## Wiki and log

Give each wiki page a title, a synthesis, and a Sources section with Markdown links to the project records or evidence. Record the most recent substantive update date and link related pages where useful. Use `entities/` for named systems, people, or organizations, `concepts/` for ideas and patterns, and `reference/` for reusable factual guides.

List every wiki page in `_wiki/index.md` with a short description. In `log.md`, add a dated entry naming the maintenance action, source, and affected project or pages. Write one entry per completed operation that changed the base.

## Git hygiene

If the knowledge base is stored in Git (especially with automated commits), add a `.gitignore` to keep binaries, database dumps, and temporary files out of history:

```gitignore
.tools/
*.tar
*.tar.gz
*.zip
*.sqlite
*.db
*.tmp
```
