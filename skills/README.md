[← Toolkit](../README.md)

# 40 standalone skills

For automatic selection, install [Astra Router](../README.md#astra-router). Its offline index includes all 40 skills.

Copy just the required folder into `.agents/skills/` in your project. Reopen Codex and invoke the name, e.g. `$loop-seam` with a clip. These are instructions. Dependencies such as FFmpeg or Blender are separate. [Skills documentation](https://developers.openai.com/codex/skills/).

```sh
mkdir -p .agents/skills
cp -R skills/loop-seam .agents/skills/
```

## Studios

- [Build a playable loop](games-prototype/SKILL.md) · `games-prototype`
- [Stage a camera move](3d-worlds-prototype/SKILL.md) · `3d-worlds-prototype`
- [Design a real-time material](shaders-prototype/SKILL.md) · `shaders-prototype`
- [Choreograph a title sequence](motion-design-prototype/SKILL.md) · `motion-design-prototype`
- [Assemble a clean cut](video-editing-prototype/SKILL.md) · `video-editing-prototype`
- [Plan a continuous sequence](ai-filmmaking-prototype/SKILL.md) · `ai-filmmaking-prototype`
- [Direct a scroll narrative](creative-websites-prototype/SKILL.md) · `creative-websites-prototype`
- [Prototype a responsive control](ui-design-prototype/SKILL.md) · `ui-design-prototype`
- [Build a stable simulation](simulations-prototype/SKILL.md) · `simulations-prototype`
- [Measure motion in footage](computer-vision-prototype/SKILL.md) · `computer-vision-prototype`
- [Build a reactive instrument](audio-prototype/SKILL.md) · `audio-prototype`
- [Tell a story with data](data-visualization-prototype/SKILL.md) · `data-visualization-prototype`
- [Design an inspectable agent](agents-prototype/SKILL.md) · `agents-prototype`
- [Ship a small utility](developer-tools-prototype/SKILL.md) · `developer-tools-prototype`
- [Prototype an interaction](experimental-prototype/SKILL.md) · `experimental-prototype`
- [Package a social visual](content-creation-prototype/SKILL.md) · `content-creation-prototype`

## Specialist tasks

- [Convert a reference clip to camera keys](camera-path/SKILL.md) · `camera-path`
- [Summarize a video visually](contact-sheet/SKILL.md) · `contact-sheet`
- [Fit subtitles to phone video](subtitle-layout/SKILL.md) · `subtitle-layout`
- [Edit to a beat grid](beat-cuts/SKILL.md) · `beat-cuts`
- [Diagnose compositing halos](alpha-check/SKILL.md) · `alpha-check`
- [Repair a motion loop](loop-seam/SKILL.md) · `loop-seam`
- [Isolate emissive bloom](glow-pass/SKILL.md) · `glow-pass`
- [Reduce scene cost](mesh-budget/SKILL.md) · `mesh-budget`
- [Audit texture memory](texture-audit/SKILL.md) · `texture-audit`
- [Light an interior](light-study/SKILL.md) · `light-study`
- [Reproduce a physics bug](physics-replay/SKILL.md) · `physics-replay`
- [Generate traversable maps](level-seed/SKILL.md) · `level-seed`
- [Pack transparent sprites](sprite-atlas/SKILL.md) · `sprite-atlas`
- [Map sections to scroll progress](scroll-story/SKILL.md) · `scroll-story`
- [Review keyboard access](focus-audit/SKILL.md) · `focus-audit`
- [Design responsive type](type-scale/SKILL.md) · `type-scale`
- [Build a waveform overview](waveform-peaks/SKILL.md) · `waveform-peaks`
- [Estimate audio offset](audio-sync/SKILL.md) · `audio-sync`
- [Check chart honesty](chart-audit/SKILL.md) · `chart-audit`
- [Visualize a tracked path](track-overlay/SKILL.md) · `track-overlay`
- [Compare visual revisions](frame-diff/SKILL.md) · `frame-diff`
- [Test an agent tool offline](tool-fixture/SKILL.md) · `tool-fixture`
- [Adapt a landscape poster](poster-crop/SKILL.md) · `poster-crop`
- [Prepare a creative project release](release-check/SKILL.md) · `release-check`

External collection · [Remotion skills](https://github.com/remotion-dev/skills)
