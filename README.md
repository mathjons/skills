# Mathias Jonsson's agent skills

**Make the hard parts of building repeatable.** Give your agent a way to turn a hunch into a testable goal, find where an interface breaks, and help you understand what ships.

## Try one skill

From a project folder with Node.js and npm installed, run:

```sh
npx skills add mathjons/skills --skill transcript-to-action
```

Choose Codex or Claude Code and install at project scope. The public install works without a GitHub account.

In a new agent session, paste the [sample transcript](examples/transcript.md) and ask: "Turn this into actions and decisions. Apply later corrections and cite the source for each item." Compare your result with the [reference output](examples/transcript-result.md). Check which due date survives the correction and what happens to the room booking. The video stays open until someone asks for it.

## Pick a skill

| Skill | Reach for it when | What you get | Try it |
| --- | --- | --- | --- |
| [transcript-to-action](skills/transcript-to-action/SKILL.md) | A voice note or transcript contains decisions, commitments, and corrections | A source-linked action list and open questions | [Corrected voice note](examples/transcript.md) |
| [define-done](skills/define-done/SKILL.md) | A project has a direction and a vague finish line | A goal with scope, proof, and a stop condition | [Import improvement](examples/define-done.md) |
| [review-ui-states](skills/review-ui-states/SKILL.md) | An interface feels fine until the user waits, cancels, or retries | Ranked findings and a test for each fix | [Cancelled upload](examples/review-ui-states.md) |
| [decision-brief](skills/decision-brief/SKILL.md) | Someone needs to make a call from scattered evidence | A one-page brief with options, a recommendation, and what might change it | [Rollout decision](examples/decision-brief.md) |
| [explain-this](skills/explain-this/SKILL.md) | You need to understand what a change does or why it works | A worked explanation and a question that checks understanding | [Request counter](examples/explain-this.md) |
| [ask-me](skills/ask-me/SKILL.md) | A proposal has unresolved choices or fragile assumptions | A decision interview, one question at a time | [Export plan](examples/skill-review-cases.md#ask-me) |
| [design-polish-ui](skills/design-polish-ui/SKILL.md) | A screen needs a visual direction or an interaction needs polish | A design, implementation, or critique with checks | [Booking screen](examples/skill-review-cases.md#design-polish-ui) |
| [delegate-and-record](skills/delegate-and-record/SKILL.md) | Independent work can move in parallel and the result needs a handoff | Scoped work orders and a durable record | [Repair guide](examples/skill-review-cases.md#delegate-and-record) |
| [project-next-steps](skills/project-next-steps/SKILL.md) | Several projects compete for attention | One next action with evidence and proof of done | [Three-project review](examples/skill-review-cases.md#project-next-steps) |
| [pr-sweep](skills/pr-sweep/SKILL.md) | Open PRs need a GitHub status check | One next action per PR with the live blockers | [Simulated PR sweep](examples/skill-review-cases.md#pr-sweep) |
| [map-process-flow](skills/map-process-flow/SKILL.md) | Handoffs, waiting, or rework slow repeatable work | A process map and a bottleneck test | [Equipment return](examples/skill-review-cases.md#map-process-flow) |
| [design-data-visuals](skills/design-data-visuals/SKILL.md) | The reader needs to compare data or understand a system | A chart, diagram, model, or critique tied to the question | [Conversion by platform](examples/skill-review-cases.md#design-data-visuals) |
| [evidence-brief](skills/evidence-brief/SKILL.md) | A day, project, or analysis needs a source-backed brief | A brief focused on what changed or needs attention | [Weekly update](examples/skill-review-cases.md#evidence-brief) |

List the catalog, update a copy, or remove it from your project:

```sh
npx skills add mathjons/skills --list
npx skills update -p transcript-to-action
npx skills remove transcript-to-action
```

## Compatibility

The collection uses the [Agent Skills format](https://agentskills.io/specification). Codex and Claude Code are the targets. The skill files are Markdown. Live reviews use the data, GitHub access, or connectors you provide. See [contributor checks](checks/README.md) for the tests and what they cover.

## About

Built by [Mathias Jonsson](https://github.com/mathjons). See the [source notes](PROVENANCE.md) for the origin of the workflows and credits that belong with them. The examples use fictional data. Reuse the collection under the [MIT license](LICENSE).
