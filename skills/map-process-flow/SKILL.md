---
name: map-process-flow
description: Map a repeatable operations workflow and diagnose where cases wait, stall, or repeat. Use for handoffs, cycle time, and bottleneck analysis.
license: MIT
---

# Map process flow

1. Define one case and the event that starts and finishes it. Specify the population, period, and clock when measuring time. Establish which steps describe current practice and which are proposed.
2. Draw the current path with owners, entry and exit events, queues, decisions, and rework loops. Use Mermaid when it clarifies the handoffs, or a table when exact step details matter. If timestamps are missing, deliver the map and name the events to instrument.
3. If timing records or estimates exist, use [Timing and queues](references/timing-and-queues.md). Show where elapsed time accumulates and separate observed waiting from possible causes. Compare queuing delay and throughput evidence before identifying a capacity constraint.
4. Give the strongest measured bottleneck or suspected constraint, the evidence, and one intervention to test. Specify the changes expected in lead time, quality, or throughput and what would disprove the hypothesis.

Finish with the map, a reproducible timing summary where data supports it, and one next experiment or measurement. Label estimates, excluded cases, and incomplete paths.
