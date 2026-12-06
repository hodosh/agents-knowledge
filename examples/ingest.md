# Example · Community seed library

All project names and notes in this example are fictional.

## First source

The user asks the agent to ingest the following note for the Seed Library project and retain findings useful for other libraries:

> 2026-05-12. We agreed to label every donated seed packet with the variety and the harvest year so volunteers can sort packets by age. Mina will draft the label template. The germination trial was suggested and is still undecided.

With permission to retain the note, the agent saves it at `projects/seed-library/sources/2026-05-12-intake-meeting.md` and links the new project from `README.md`. The relevant part of `projects/seed-library/README.md` becomes:

```markdown
## Decisions

- 2026-05-12 · Label donations with variety and harvest year so volunteers can sort packets by age. [Intake meeting](sources/2026-05-12-intake-meeting.md)

## Tasks

### Open

- [ ] Mina to draft the packet label template. [Intake meeting](sources/2026-05-12-intake-meeting.md)

### Done

## Sources

- [2026-05-12 intake meeting](sources/2026-05-12-intake-meeting.md)
```

The agent links the open task from `TASKS.md`. The germination trial stays in the meeting note with its proposed status. It creates `_wiki/concepts/donation-labels.md`:

```markdown
# Donation labels

Updated 2026-05-12.

Record the information volunteers need for sorting at intake. The Seed Library uses variety and harvest year to sort packets by age.

## Sources

- [Seed Library decision](../../projects/seed-library/README.md#decisions)
```

The agent adds `[Donation labels](concepts/donation-labels.md)` to `_wiki/index.md` and adds a dated entry to `log.md`.

## Later source

> 2026-05-19. Donors rarely know the harvest year. We decided to label packets with variety and intake date. Mark harvest year as optional. Mina delivered the updated template.

The agent retains and links the second note, marks the first decision as superseded, records the replacement with its reason and source, and moves Mina's task to Done with the completion date. It removes the completed task from `TASKS.md` and revises the wiki page to describe intake date as the current sorting field. The wiki page keeps the project link so readers can trace both decisions.
