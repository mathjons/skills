---
name: explain-this
description: Teach the mechanism or reasoning inside a paper, code diff, design, or other supplied artifact. Use when the user wants to understand how it works, why it matters, or what changes under a different assumption.
license: MIT
---

# Explain this

1. Locate the part of the artifact the user wants to understand. Ground the explanation in what you can inspect. If an essential part is missing, ask for it or explain the part you can see and mark the gap.
2. Match the user's level using their question and vocabulary. Start with the part that answers their question. Then walk through one concrete case, from what goes in to what changes and why. Point to the relevant passage, line, element, or data as you go.
3. Explain the assumption or boundary that most affects the result. State what would happen if it changed. Mark conclusions you inferred from the artifact.
4. When the user wants to learn the mechanism, end with one optional prediction or teach-back question tied to the example. Respond to their reasoning before moving on. Offer short review cards if they ask to revisit the material.

A reader should be able to explain the change in their own words or predict how a nearby case behaves. Ask for more detail about their background only when it would change the explanation.
