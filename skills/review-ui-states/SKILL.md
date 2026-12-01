---
name: review-ui-states
description: Review an interface through loading, streaming, approval, interruption, errors, and recovery. Use when the request concerns state changes, async controls, or what users see and can do while work is in progress.
license: MIT
---

# Review UI states

1. Identify the task the user is trying to finish and the moment it becomes unclear. Trace the path from the first click through the result. Check the states that actually apply, including cancellation or a second attempt when either is possible.
2. At each relevant state, check what the user can see, what they can do, and what happens to their work if they stop or retry. Look for input that gets lost, controls that run twice, stale results, focus that moves or disappears, and status that users cannot perceive. For an approval step, check that the action and its consequences are clear before it runs.
3. Ground each finding in a screen, observed input sequence, trace, or specific code path. A still image supports observations about that frame. Label any transitions you can only infer, and give the shortest way to check them.
4. Order findings by harm to the task. For each one, give the state and trigger, observed behavior, user impact, proposed change, and a way to verify it. Prefer the smallest change that lets the user finish or recover.

Report gaps in the reviewed flow and checks that remain open. Apply changes only if the user asks.
