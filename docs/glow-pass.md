[← Field notes](README.md)

# Isolate emissive bloom

### Procedure

1. Render emissive objects to a separate mask.
2. Blur a downsampled buffer.
3. Add before tone mapping.

### Evidence

Deliver toggleable bloom pass. Measure unchanged text outside the mask. Keep source, settings and output in separate paths.

### Codex brief

> Isolate emissive bloom on the attached source. Render emissive objects to a separate mask. Blur a downsampled buffer. Add before tone mapping. Return toggleable bloom pass. Measure unchanged text outside the mask. List any assumptions and flag the least reliable measurement.

[Installable skill](../skills/glow-pass/SKILL.md)
