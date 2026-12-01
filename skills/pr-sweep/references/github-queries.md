# GitHub queries and readiness

For a named owner, list repositories with a paginated query and collect the open PR count for each. Keep archived repositories in the coverage summary if they have open PRs. Confirm authentication to the right GitHub host when the result unexpectedly excludes known private repositories. The list reflects what the current account can access.

```sh
gh api graphql --paginate -f owner=OWNER -f query='
query($owner:String!, $endCursor:String) {
  repositoryOwner(login:$owner) {
    repositories(first:50, after:$endCursor, ownerAffiliations:[OWNER]) {
      nodes { nameWithOwner isArchived pullRequests(first:1, states:[OPEN]) { totalCount } }
      pageInfo { hasNextPage endCursor }
    }
  }
}'
```

For each repo with open PRs, use its count as the list limit. If the count and returned rows differ, refresh that repo's count and retry once. Report changes or access limits that prevent reconciliation. For a sweep of one repo, get the count first or state and disclose a scan limit.

```sh
gh pr list --repo OWNER/REPO --state open --limit OPEN_COUNT --json number,title,url,createdAt,updatedAt,isDraft,headRefOid,mergeable,mergeStateStatus,reviewDecision,reviewRequests,statusCheckRollup
gh pr checks NUMBER --repo OWNER/REPO --required --json bucket,name,link,workflow
```

Read returned check buckets even when the command returns a failure or pending exit status. If retrieval itself fails, preserve that gap in the report.

Use these readiness signals:

| Evidence | Next action |
| --- | --- |
| Draft or archived repository | Ask the person responsible whether to proceed. Treat archived repos as read-only. |
| Requested changes or missing required review | Address the named feedback or obtain the required review. |
| A failed required check on the current head | Inspect or fix the named failing check. |
| A pending required check or merge queue entry | Wait for the named check or queue, with its link when available. |
| Conflict or required base update | Resolve the conflict or bring the branch up to date. |
| Mergeable, policy state clear, applicable reviews and checks satisfied | Ready for the user's merge decision. |
| Unknown merge state, inaccessible checks, or policy block with no visible cause | Verify the missing signal before giving merge advice. |

A clean diff or passing optional checks alone establishes no merge readiness. A failing optional check can still warrant attention. A missing rollup leaves CI unknown unless repository evidence establishes that no applicable check is required. [GitHub CLI PR list](https://cli.github.com/manual/gh_pr_list) · [GitHub CLI PR checks](https://cli.github.com/manual/gh_pr_checks)
