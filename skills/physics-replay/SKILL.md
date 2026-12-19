---
name: physics-replay
description: "Reproduce a physics bug. Use when the requested deliverable is minimal replay fixture."
---

# Reproduce a physics bug

Inspect the available source and establish a reproducible baseline. Work on a copy. Ask for the missing input if the result depends on it.

Capture seed, solver step and inputs by tick. Replay without wall-clock dependencies. Bisect the earliest mismatch.

Return minimal replay fixture. Include the exact command or interaction to reproduce it.

**Acceptance** — Repeat twice and compare transforms within a stated tolerance. Attach evidence, mark unavailable checks and preserve the original.
