---
name: review-context
description: Review Alex's Claude memories and/or past session transcripts across repos, then move what belongs in shared context (global or repo `CLAUDE.md`, rules, skills, `docs/`) out of memory and turn repeated corrections into rules. Use when Alex asks for a memory review, asks what he keeps correcting or reminding Claude about, or wants to extract skills or rules from past sessions.
---

# Review context

Two sources, one process. A **memory review** reads `~/.claude/projects/*/memory/*.md`. A **session review** reads the transcripts in `~/.claude/projects/*/*.jsonl` for things Alex repeatedly corrects. Do whichever Alex asked for; ask only if it's unclear.

## 1. Gather

- **Memories:** read every memory file in full across all projects, plus each `MEMORY.md` index.
- **Sessions:** run `scripts/find_corrections.py --exclude <current session ID>` (add `--since YYYY-MM-DD` to narrow it, `--pattern` to search for a specific complaint). It prints each short user message that looks like a correction with the reply before it. Read the reply before deciding what the complaint was about: "try again" after an API error or expired login is not a behavior problem.

## 2. Compare with what's already shared

Read Alex's own config, two levels up from this skill's base directory: `../../CLAUDE.md`, `../../rules/`, and every skill in `../`. Then read, for each repo involved its `CLAUDE.md`, `.claude/rules/`, `.claude/skills/` and `docs/`.

- Drop session complaints a rule already covers if the rule is newer than the complaint (`git log --format="%ad %s" --date=short -- <file>`). Older than the complaint and still failing means the rule's wording needs work.
- Flag memories that conflict with a rule, and propose resolving the conflict in the rule.

## 3. Categorize

Put every item in exactly one bucket:

| Bucket | Goes to |
|---|---|
| Alex's preference across repos | `../../CLAUDE.md`, or a path-scoped `../../rules/*.md` when it only applies to some files |
| Convention anyone in the repo needs | repo `CLAUDE.md`, `.claude/rules/`, or `docs/` for design context |
| A procedure someone starts on purpose | a new or existing skill (repo or global) |
| Live work, dated measurements, incident history | stays in memory |
| Finished work | a `docs/` entry if the context is worth keeping, otherwise delete |
| Not Claude's behavior (auth expiry, API errors, tooling) | report it, change nothing |

Present this as one table (item, source, count or repo, bucket, proposed destination). After every round of changes, show the updated table again without being asked.

## 4. Verify, then propose

- Check every factual claim against the default branch before it moves into shared context. Anything that only exists on an unmerged branch stays in memory.
- Write global rules generically: no language- or repo-specific examples unless the rule lives in a scoped rules file.
- Keep a memory's strength: a default preference becomes a `PREFER`, not a `NEVER`.
- Follow the global `CLAUDE.md` format (`**ALWAYS**`/`**PREFER**`/`**NEVER**` bullets).
- Propose the exact text and its destination with `AskUserQuestion` before writing anything.

## 5. Apply

- Write the approved text.
- Trim each affected memory to what the shared version leaves out, or delete it if nothing is left. Update the `MEMORY.md` index and fix any `[[links]]` that now point nowhere.
- Commit with `/commit`. Repo changes go on a new branch off the default branch, split into small commits ordered so docs exist before anything points at them. Dotfiles changes go straight to `main`.

## 6. Report

End with the numbers (memories before → after per repo, rules added, complaints left unaddressed) and anything still open, such as memories to trim once a branch merges.
