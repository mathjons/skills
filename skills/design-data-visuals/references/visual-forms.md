# Visual forms and checks

Choose the form by what the reader needs to do.

| Question | Start with | Check |
| --- | --- | --- |
| How much more or less? | Bars or dots on a shared scale. Use a table for exact lookup. | Use a zero baseline for length marks. Directly label units and important values. |
| What changed over time? | Lines or small multiples on aligned periods. | Show gaps and compare the same periods or cohort tenure. |
| How do values vary? | A distribution or interval plot. | Show the sample size and say what the intervals mean. |
| Are two measures related? | Scatterplot, with groups distinguished only where useful. | Keep the observed population clear and avoid causal claims from correlation. |
| Where does the change happen? | A waterfall when contributions reconcile, or an ordered funnel when stages track the same eligible population. | Verify the total or denominator at each stage. |
| How does the system work? | A labeled diagram for roles, events, flow, or dependencies. | Use direction and labels to convey meaning. Prefer Mermaid for a compact static structure. |
| What happens if an input changes? | A small model with a meaningful control and a visible result. | Label assumptions and valid input range. Provide a known starting state and a way to recover it. |

Use a map when location matters to the conclusion. Use motion when the sequence changes understanding. Keep core comparisons visible at rest. If custom layout matters, check the reading path on desktop and phone or in the actual export; keep controls near the view they change. Reserve complex rendering for needs that simple marks or diagrams cannot meet, and provide a usable static or text alternative.

For an implementation, bind marks to verified values. Retain units, filters, treatment of missing data, and relevant transformations in source notes. Choose source-linked tables or a text summary when the target cannot render the intended visual. For an existing report or dashboard, preserve its established renderer, data bindings, and export behavior when revising the visual.
