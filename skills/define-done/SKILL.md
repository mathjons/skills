---
name: define-done
description: Turn a stated intent into a verifiable objective with scope, evidence, and a stop condition. Use when asked to define success, clarify what done means, or set a tracked goal.
license: MIT
---

# Define done

1. State the outcome that should be true at the end. Name the artifact, workflow, or environment that changes. Carry forward the user's scope and constraints.
2. Specify how to verify it. Name the observation, test, or artifact, plus the threshold and measurement conditions when they matter. Prefer a supported number or a binary check. Use a baseline when the claim is about improvement.
3. Name the condition that ends the attempt without success, such as a decision that requires the user or a scope boundary that the work cannot cross. Ask one question if a missing choice changes the target or how it can be checked.
4. Return the objective and its completion checks in terms someone else can verify. Include the stop condition and any open assumption that changes the outcome.

If the user explicitly asks to create a tracked goal, inspect the active goal through the host's goal tool when available. Continue a matching goal. For a conflicting goal, ask which objective takes priority. Create a new goal only when the tool is available and the request authorizes it. Include a token budget only when the user specifies one. If tracking is unavailable, return the goal text and state that it is a draft.
