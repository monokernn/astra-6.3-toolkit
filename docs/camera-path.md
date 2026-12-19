[← Field notes](README.md)

# Convert a reference clip to camera keys

### Procedure

1. Mark cuts and track a foreground edge against a distant landmark.
2. Separate zoom from translation using parallax.
3. Fit a spline per shot.

### Evidence

Deliver camera.csv with frame, xyz, rotation and focal length. Overlay five frames and report drift in pixels. Keep source, settings and output in separate paths.

### Codex brief

> Convert a reference clip to camera keys on the attached source. Mark cuts and track a foreground edge against a distant landmark. Separate zoom from translation using parallax. Fit a spline per shot. Return camera.csv with frame, xyz, rotation and focal length. Overlay five frames and report drift in pixels. List any assumptions and flag the least reliable measurement.

[Installable skill](../skills/camera-path/SKILL.md)
