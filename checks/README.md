# Contributor checks

Run the same static checks as GitHub Actions:

```sh
python -m pip install -r checks/requirements.txt
python checks/check_skills.py
```

For a behavior check, work in a fresh project. Install the target skill, start a fresh agent session, and give it the example input. Check one normal case, one boundary case, and one unrelated prompt. Run the checks separately in Codex and Claude Code when preparing a release.

| Skill | Normal case | Boundary case | Unrelated request |
| --- | --- | --- | --- |
| transcript-to-action | Use the [transcript](../examples/transcript.md). Check that Friday replaces Thursday, the room disappears from the action list, and the tentative video stays open. | Remove the Friday correction and give two contradictory dates with no resolution. The result states the conflict and cites both sources. | "Correct the typos in this transcript." |
| define-done | Use the [import request](../examples/define-done.md). The goal preserves API compatibility and gives a test for row errors and duplicate-free retries. | Omit the baseline and ask for a success measure. The answer provides a verifiable check without inventing a percentage. | "Explain why this import failed." |
| review-ui-states | Use the [import flow](../examples/review-ui-states.md). The delayed first result ranks as a failure and the test uses two imports. | Supply only one screenshot of the loading state. The review marks recovery and focus behavior as unverified. | "Pick a typeface for the Results heading." |
| decision-brief | Use the [rollout notes](../examples/decision-brief.md). The brief puts Maya's choice first and connects the recommendation to retry evidence. | Remove the evidence that either option is viable. The answer gives a conditional recommendation or identifies the missing fact. | "Copyedit these rollout notes." |
| explain-this | Use the [search example](../examples/explain-this.md). The explanation walks through two out-of-order requests and offers a prediction question. | Remove the conditional from the snippet. The explanation calls out that the shown code cannot guard rendering. | "Rename the variables in this diff." |

The [new skill examples](../examples/skill-review-cases.md) include observable checks for all nine rewrites. For review-only or fixture prompts, check that the agent limits itself to the supplied scope. Test automatic routing separately from a run that names a skill.

For the flagship, compare the same transcript prompt with and without the skill. Check the due date, cancelled task, uncertain owner, and both correction sources. The [reference result](../examples/transcript-result.md) gives an answer to compare against.
