[← Field notes](README.md)

# Build a waveform overview

### Procedure

1. Decode to PCM.
2. Compute min and max per pixel bucket across channels.
3. Cache progressively smaller levels.

### Evidence

Deliver peak data and timeline canvas. Preserve a one-sample impulse when zoomed out. Keep source, settings and output in separate paths.

### Codex brief

> Build a waveform overview on the attached source. Decode to PCM. Compute min and max per pixel bucket across channels. Cache progressively smaller levels. Return peak data and timeline canvas. Preserve a one-sample impulse when zoomed out. List any assumptions and flag the least reliable measurement.

[Installable skill](../skills/waveform-peaks/SKILL.md)
