---
name: pr-sweep
description: Sweep open GitHub pull requests for a repo or owner and rank next actions using live review, check, and merge status.
license: MIT
---

# PR sweep

1. Resolve the repo or owner from the request. In a checkout, use that repo unless the user asks for a wider sweep. For multiple repos, use the named owner or an explicit list. Read current GitHub records through the CLI or an available connector.
2. Enumerate open PRs and check coverage. For the CLI path, use [GitHub queries and readiness](references/github-queries.md). Fetch draft status, head SHA, review decision, merge state, and checks. Verify decisive blockers against the current head. Report repos or pages you could not read.
3. Assign one next action from the strongest verified blocker. A single green signal is insufficient. Check draft state, conflicts, required reviews, required checks, and other known repository restrictions before calling a PR ready. Treat missing or unsettled merge evidence as unknown. Verify the name of a failing check or pending review when it materially changes the next action.
4. Return a table with PR link, age from creation, CI, review, merge state, and one next action. Put verified ready items first, then PRs needing intervention, then waiting or unknown. Include the coverage limit and the time of the sweep.

This is a read-only report. The user controls merges, closes, reviews, comments, and reruns.
