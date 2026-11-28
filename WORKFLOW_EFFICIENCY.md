# Working Efficiency Policy

This repository is the durable project record, not a reason to add ceremony to every edit.

## Default rule: smallest sufficient workflow

- **L0 — micro edit:** typo, wording, title, one-line change, formatting tweak. Edit directly. No tests, no broad review, no progress-log update, no Git commit, and no cloud sync unless explicitly requested or the environment requires a save action.
- **L1 — bounded task:** one slide, one paper note, one small script or formula change. Inspect only the affected material. Run only the directly relevant check if correctness depends on it. Save the changed artifact; commit only when it forms a useful checkpoint.
- **L2 — substantial change:** new module, algorithm change, multi-file refactor, experiment, formal report release, or anything safety-/data-critical. Plan, perform relevant tests, review affected files, and commit a checkpoint.

## Persistence without overhead

1. Keep the active working copy in the current Work/Codex workspace.
2. Do not push every intermediate edit. Batch commits at natural milestones or before switching environments.
3. Do not update `PROGRESS.md` for trivial edits. Update it only when a meaningful task, decision, result, or blocker changes.
4. Keep `NEXT_SESSION.md` concise. Update it when the next action or project state materially changes, not after every message.
5. Before ending a substantial work session, make one checkpoint commit and ensure all user-authored deliverables are in the repository or explicitly identified as local-only.
6. Never run the entire test suite for a change that cannot affect it. Select checks based on the changed files and risk.

## User-facing behavior

- Assume L0 unless the user asks for more or the task clearly has broader impact.
- Do not ask for confirmation before harmless, reversible edits.
- State briefly what changed and whether anything was committed.
- If a check was skipped, say so only when relevant; do not manufacture a test report.
- During urgent deliverables, prioritize a usable deliverable first. Documentation and cleanup can follow.

## Portability

The repository is the portable source of truth for project-authored content. Original papers and other files excluded by copyright policy remain in the user's local library. A new Codex/Work session should read the README and the relevant task note, not perform a full repository audit by default.
