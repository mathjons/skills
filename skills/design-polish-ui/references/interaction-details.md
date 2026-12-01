# Interaction details

Use these checks when the work changes a component's feedback, motion, or gestures.

- **Response.** Keep frequent actions immediate. A press, key, or tap should acknowledge the action before any flourish finishes. Use motion when it clarifies an origin, a result, continuity, or what the user controls.
- **Motion.** Start with the smallest travel and duration that convey the change. Anchor overlays to their trigger when that relationship matters. Use an interruptible transition when a control can be toggled again during playback. Check the actual behavior under load before making performance claims.
- **Input.** Keep the hit area stable during feedback. Make key actions reachable by keyboard and touch. For a drag, handle cancellation and provide an alternative for users who cannot drag. Give adjacent tooltips a shared delay policy where the component system supports it. Essential actions and instructions must be available without hover.
- **Accessibility.** Keep visible focus, state announcements where relevant, and the same information in reduced-motion mode. Remove unnecessary travel and replay. Verify the reduced-motion state with the same input sequence.
- **Review.** Repeat an action quickly, reverse it halfway, and test the failure path where applicable. Record the observed state, the change, and a check that proves the user can complete the task.
