[← Toolkit](../README.md)

# Working with GPT-6.3 Astra

[OpenAI release](https://openai.com/index/introducing-gpt-6-3-astra/) · [Skills guidance](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra)

## 01 / Afterlight

[Explore the pool](https://afterlight-piscine-des-ormes.openai.chatgpt.site/) · [Thomas Ricouard’s build notes](https://developers.openai.com/blog/building-afterlight-with-astra)

Astra helped build a walkable Three.js pool. The expensive bounced lighting is computed ahead of time with a C++ path tracer. Reflections in shallow water change at runtime. Watch the shaded wall beneath the windows, then move sideways and watch the puddles.

**Our remix brief**

> Build a derelict indoor railway station. Fix the sun angle and bake one diffuse bounce into the static walls. Keep puddle reflections view-dependent. Give me switches for direct light, bounce and puddles. Save three matched comparisons from the platform edge. Start with one bay before repeating the architecture.

## 02 / Tennis trajectory

[OpenAI demonstration — visual and audio intelligence](https://openai.com/index/introducing-gpt-6-3-astra/)

In the published example Astra combined a generated tennis rally with racket-hit sounds to estimate a 3D trajectory from a single view. The camera geometry and timing matter. Multiple depth paths may agree with the same pixels.

**Our remix brief**

> Take my fixed-camera practice clip. Mark court corners, visible bounces and audible contacts. Estimate the ground plane from court geometry. Fit a family of plausible arcs and overlay them on the source. Flag unobserved segments, plot a top view and report the pixel residual for each visible contact. State which height estimates depend on assumptions.

## How to run a creative review

1. Select GPT-6.3 Astra where available. Open a working copy of the project. Provide the reference and the target output size.
2. Specify what must remain fixed, what may change and one visible failure condition. Include a short reproducible command.
3. For video, use an interface that accepts the source. Otherwise supply timed frames, a shot list and relevant audio markers. A still alone cannot establish timing.
4. Save the first working pass. Compare the same camera, frame, viewport and seed after each change.
5. For longer sessions keep a file with the last passing command, current artifact paths, known failures and next test. Resume by rerunning that command.
6. Load only relevant skills. Put large examples in linked files. If tools are unavailable, request the command and a clear statement of which checks were skipped.
