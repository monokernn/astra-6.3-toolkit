[← Field notes](README.md)

# Reproduce a physics bug

### Procedure

1. Capture seed, solver step and inputs by tick.
2. Replay without wall-clock dependencies.
3. Bisect the earliest mismatch.

### Evidence

Deliver minimal replay fixture. Repeat twice and compare transforms within a stated tolerance. Keep source, settings and output in separate paths.

### Codex brief

> Reproduce a physics bug on the attached source. Capture seed, solver step and inputs by tick. Replay without wall-clock dependencies. Bisect the earliest mismatch. Return minimal replay fixture. Repeat twice and compare transforms within a stated tolerance. List any assumptions and flag the least reliable measurement.

[Installable skill](../skills/physics-replay/SKILL.md)
