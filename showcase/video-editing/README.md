[← Toolkit](../../README.md) / [All prompts](../../prompt-library/video-editing.md)

# Video Editing

Assemble a clean cut. Use frame indices for edit decisions.

These are original remix briefs inspired by the linked tools. Attribution belongs to each upstream project.

## FFmpeg · a vertical highlight export

[Explore FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg)

**Build**

```text
Use FFmpeg to prototype a vertical highlight export. Inspect the upstream examples and confirm the installed version first. Use frame indices for edit decisions. Start with a minimal local fixture. Probe frame rate and sample rate. Give me a run command and capture the result. For acceptance, check the first and last audio transients and document what happened.
```

**Stress test**

```text
Review the current prototype of a vertical highlight export. Reproduce this edge case — check the first and last audio transients. Save the smallest failing input. Inspect audio sync at the last cut. If a defect is visible, change one variable at a time and compare the same input before and after. Return evidence and any unresolved limitation.
```

## moviepy · a split-screen interview

[Explore Zulko/moviepy](https://github.com/Zulko/moviepy)

**Build**

```text
Use moviepy to prototype a split-screen interview. Inspect the upstream examples and confirm the installed version first. Use frame indices for edit decisions. Start with a minimal local fixture. Probe frame rate and sample rate. Give me a run command and capture the result. For acceptance, align a shared clap and document what happened.
```

**Stress test**

```text
Review the current prototype of a split-screen interview. Reproduce this edge case — align a shared clap. Save the smallest failing input. Inspect audio sync at the last cut. If a defect is visible, change one variable at a time and compare the same input before and after. Return evidence and any unresolved limitation.
```

## lossless-cut · a keyframe-aware trimming tool

[Explore mifi/lossless-cut](https://github.com/mifi/lossless-cut)

**Build**

```text
Use lossless-cut to prototype a keyframe-aware trimming tool. Inspect the upstream examples and confirm the installed version first. Use frame indices for edit decisions. Start with a minimal local fixture. Probe frame rate and sample rate. Give me a run command and capture the result. For acceptance, cut between two keyframes and document what happened.
```

**Stress test**

```text
Review the current prototype of a keyframe-aware trimming tool. Reproduce this edge case — cut between two keyframes. Save the smallest failing input. Inspect audio sync at the last cut. If a defect is visible, change one variable at a time and compare the same input before and after. Return evidence and any unresolved limitation.
```

## auto-editor · a silence-aware rough cut

[Explore WyattBlue/auto-editor](https://github.com/WyattBlue/auto-editor)

**Build**

```text
Use auto-editor to prototype a silence-aware rough cut. Inspect the upstream examples and confirm the installed version first. Use frame indices for edit decisions. Start with a minimal local fixture. Probe frame rate and sample rate. Give me a run command and capture the result. For acceptance, preserve quiet consonants and document what happened.
```

**Stress test**

```text
Review the current prototype of a silence-aware rough cut. Reproduce this edge case — preserve quiet consonants. Save the smallest failing input. Inspect audio sync at the last cut. If a defect is visible, change one variable at a time and compare the same input before and after. Return evidence and any unresolved limitation.
```

## OpenTimelineIO · a portable edit list

[Explore AcademySoftwareFoundation/OpenTimelineIO](https://github.com/AcademySoftwareFoundation/OpenTimelineIO)

**Build**

```text
Use OpenTimelineIO to prototype a portable edit list. Inspect the upstream examples and confirm the installed version first. Use frame indices for edit decisions. Start with a minimal local fixture. Probe frame rate and sample rate. Give me a run command and capture the result. For acceptance, round-trip a dissolve and document what happened.
```

**Stress test**

```text
Review the current prototype of a portable edit list. Reproduce this edge case — round-trip a dissolve. Save the smallest failing input. Inspect audio sync at the last cut. If a defect is visible, change one variable at a time and compare the same input before and after. Return evidence and any unresolved limitation.
```

## PyAV · a frame-accurate contact sheet

[Explore PyAV-Org/PyAV](https://github.com/PyAV-Org/PyAV)

**Build**

```text
Use PyAV to prototype a frame-accurate contact sheet. Inspect the upstream examples and confirm the installed version first. Use frame indices for edit decisions. Start with a minimal local fixture. Probe frame rate and sample rate. Give me a run command and capture the result. For acceptance, sample a variable-rate clip and document what happened.
```

**Stress test**

```text
Review the current prototype of a frame-accurate contact sheet. Reproduce this edge case — sample a variable-rate clip. Save the smallest failing input. Inspect audio sync at the last cut. If a defect is visible, change one variable at a time and compare the same input before and after. Return evidence and any unresolved limitation.
```
