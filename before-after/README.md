[← Toolkit](../README.md)

# Visual review

Keep the original file. Record a matched frame from both files at the same viewport and animation phase.

```sh
ffmpeg -i before.png -i after.png -filter_complex hstack -frames:v 1 pair.png
ffmpeg -i before.png -i after.png -filter_complex "blend=all_mode=difference" -frames:v 1 diff.png
```

Check changed regions against the brief. Mask clocks and randomized particles first. Compare motion separately with [loop seam](../docs/loop-seam.md).
