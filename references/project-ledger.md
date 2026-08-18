# H3 Project Ledger

Use a project ledger for a long-running, multi-segment, reference-heavy, or repeatedly tested video project. Its purpose is to preserve the current approved state without rereading the whole conversation or leaking rejected drafts into the next prompt.

## Operating rules

- Keep one ledger per video project. Never reuse its rejected ideas, constraints, or lessons in another project.
- Store the current state, not a transcript. Replace superseded decisions instead of appending every discussion.
- Mark creative decisions as `approved`, `tentative`, or `rejected`. Only `approved` facts may enter a copy-ready prompt unless the user explicitly reopens a decision.
- Keep rejected material in a short project-local note only when it prevents the same mistake from recurring. Do not copy that note into the H3 prompt.
- After a generation, record observable results separately from diagnosis. Change one diagnosed dimension at a time when practical.
- On context compaction or task resumption, read the ledger first. Consult older conversation only for a fact the ledger does not contain.
- When a segment is complete, preserve its final prompt, reference order, bridge state, and output location. Do not reconstruct them from memory.

## Suggested location

Use a project-owned path such as:

```text
projects/<project-slug>/h3-project-ledger.md
```

Do not create a ledger in the skill directory. The skill contains reusable instructions; the project directory contains project state.

## Compact template

```markdown
# <Project title> — H3 Project Ledger

Updated: <date and time>
Current phase: concept | references | prompt | generation | review | complete
Target: <duration, aspect ratio, platform, generation mode>

## Approved creative state
- Purpose / desired response:
- Medium and visual contract:
- Palette and color ownership:
- Subject identifiers:
- Scene or event order:
- Motion and transition logic:
- Sound identity:
- Ending / exact text:

## Segment map
| Segment | Duration | Approved content | Opening state | Ending bridge | Status |
|---|---:|---|---|---|---|

## Reference map
| Asset | Role | Exact keyframe? | Must retain | Must not bind accidentally |
|---|---|---|---|---|

## Current prompt
- File or latest approved text:
- Reference upload order:

## Generation runs
| Run | Segment | Input mode | Result file | Observable result | Diagnosis | Next single change |
|---|---|---|---|---|---|---|

## Open decisions
- <Only unresolved questions that can materially change the result>

## Project-local rejected decisions
- <Concise reason; never copy into the generation prompt>

## Next action
- <One concrete next step>
```

## Update protocol

1. When the user approves a concept, move it into `Approved creative state` and remove the superseded tentative wording.
2. When reference images are approved, freeze their file paths, numbering, and roles in `Reference map`.
3. Before writing a prompt, confirm that every timeline block uses only approved content.
4. After generation, log what is visible in the output before explaining why it happened.
5. If the user accepts a segment, mark it complete and protect it from unrelated revisions.
