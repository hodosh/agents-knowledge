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

Choose an intake label by starting with the sorting decision volunteers need to make. For sorting by age, identify which date donors or intake staff can reliably supply.

## Sources

- [Seed Library decision](../../projects/seed-library/README.md#decisions)
```

The agent adds `[Donation labels](concepts/donation-labels.md)` to `_wiki/index.md` and adds a dated entry to `log.md`. The label fields chosen for this library stay in its project decision. In this fictional base, wiki readers may open the project README linked as evidence.

## Handoff to the next session

> 2026-05-15. Mina checked that the draft prints at the intended size. The volunteer coordinator needs to confirm which date can reliably be recorded before Mina can finish the template.

The agent saves the update as `sources/2026-05-15-label-test.md` under the project. It keeps the task open and edits the same entry:

```markdown
- [ ] Mina to draft the packet label template. [Intake meeting](sources/2026-05-12-intake-meeting.md)
  - **Verified:** The draft prints at the intended size. [Print test](sources/2026-05-15-label-test.md)
  - **Blocked by:** The volunteer coordinator has yet to confirm the date field.
  - **Next:** Confirm the date field with the coordinator and update the template.
```

The next agent reads the task and checks whether the coordinator has replied before continuing the template work.

## Later source

> 2026-05-19. Donors rarely know the harvest year. We decided to label packets with variety and intake date. Mark harvest year as optional. Mina delivered the updated template.

The agent retains and links the note, marks the first decision as superseded, records the replacement with its reason and source, and moves Mina's task to Done with the completion date. It removes the task from `TASKS.md`. In the wiki, the agent adds the broader finding that an intake date can support sorting by time in inventory when the age of the donation itself is unknown. The choice to use intake date and make harvest year optional stays in the project record.
