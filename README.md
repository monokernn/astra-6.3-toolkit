![Astra 6.3 Toolkit](media/hero.png)

<p align="center"><a href="https://x.com/monokern"><img src="media/twitter.svg" alt="𝕏   @monokern" height="34"></a>　<a href="https://substack.com/@monokern"><img src="media/substack.svg" alt="Substack ↗" height="34"></a>　<a href="LICENSE"><img src="media/license.svg" alt="MIT License" height="34"></a></p>

<p align="center"><b>40 Codex skills · 192 build and review prompts · 20 workflows</b><br>Independent toolkit by @monokern for working with GPT-6.3 Astra.</p>

<p align="center"><a href="QUICKSTART.md">Quickstart</a>　 /　 <a href="skills/">Skills</a>　 /　 <a href="prompt-library/">Prompts</a>　 /　 <a href="#games-made-with-astra">Games</a>　 /　 <a href="tricks/">52 tips</a>　 /　 <a href="mcp-servers/">MCP</a></p>

## Find a skill

Search by task, then use the exact skill name to read its instructions. Runs offline with Python 3.

![Terminal walkthrough showing real toolkit.py output](media/search.gif)

```sh
git clone https://github.com/monokernn/astra-6.3-toolkit.git
cd astra-6.3-toolkit
python toolkit.py camera
python toolkit.py camera-path
```

[Install a skill in Codex](skills/) · [Browse all 40](skills/) · [Read the CLI](toolkit.py)

| I want to… | Skill | What to check |
|---|---|---|
| Replay a physics bug | [physics-replay](skills/physics-replay/) | First divergent tick |
| Test a website without a mouse | [focus-audit](skills/focus-audit/) | Focus after closing a dialog |
| Debug an agent offline | [tool-fixture](skills/tool-fixture/) | No external calls on retry |
| Check a data story | [chart-audit](skills/chart-audit/) | Recalculate three plotted values |
| Cut a trailer to music | [beat-cuts](skills/beat-cuts/) | Frame drift at the final beat |
| Recover a camera move | [camera-path](skills/camera-path/) | Parallax against distant landmarks |

## Games made with Astra

Each preview opens the creator’s original post describing their use of GPT-6.3 Astra.

| Racing & sports | Flight & rhythm |
|---|---|
| [![Coastline GT](https://raw.githubusercontent.com/VibeClip/awesome-gpt-6-3-astra/main/assets/previews/2131548839593324577.webp)](https://x.com/cfenghub/status/2131548839593324577)<br>**Coastline GT** · [@cfenghub](https://x.com/cfenghub/status/2131548839593324577) | [![Dragon flight](https://raw.githubusercontent.com/VibeClip/awesome-gpt-6-3-astra/main/assets/previews/2131504327927955821.webp)](https://x.com/Buildwahab/status/2131504327927955821)<br>**Dragon flight** · [@Buildwahab](https://x.com/Buildwahab/status/2131504327927955821) |
| [![Sunbreak Skate](https://raw.githubusercontent.com/VibeClip/awesome-gpt-6-3-astra/main/assets/previews/2131490628240625900.webp)](https://x.com/meow2149/status/2131490628240625900)<br>**Sunbreak Skate** · [@meow2149](https://x.com/meow2149/status/2131490628240625900) · [Play](https://sunbreak-skate-bay.toastydish.chatgpt.site/) | [![Mochi Matsuri](https://raw.githubusercontent.com/VibeClip/awesome-gpt-6-3-astra/main/assets/previews/2131558789879136442.webp)](https://x.com/_nilni/status/2131558789879136442)<br>**Mochi Matsuri** · [@_nilni](https://x.com/_nilni/status/2131558789879136442) · [Play](https://www.aigameshare.com/games/mochi-matsuri-taiko-rhythm-game?play=1&mode=fullscreen) |

**More playable builds**　[Afterlight · explore an abandoned pool](https://afterlight-piscine-des-ormes.openai.chatgpt.site/) · [Build notes](https://developers.openai.com/blog/building-afterlight-with-astra)　 /　 [Astra Rally · drive a stage](https://astra-rally.netlify.app/) · [Tim Potter’s write-up](https://timpotter.dev/blog/astra-rally/)

## Try a remix

**Game design**　[12 game prompts](prompt-library/games.md) · [Physics replay](skills/physics-replay/) · [Level generation](skills/level-seed/)

```text
Build a one-button rhythm game in a single HTML file. Generate a drum
beat with Web Audio. Schedule the notes on the audio clock and score
each tap in milliseconds. Show early and late hits in different colors.
Add a calibration round and test what happens after switching tabs.
```

**Agent testing**　[12 agent prompts](prompt-library/agents.md) · [Tool fixtures](skills/tool-fixture/)

```text
Reproduce a failed agent run offline. Replace the tool with three
fixtures — success, timeout and malformed JSON. Trace each retry.
Fail the test if a write is repeated or a live request escapes.
```

## Film, music and simulation

| Motion & interaction | Sound & science |
|---|---|
| [![Pixel film · 624 frames](https://raw.githubusercontent.com/VibeClip/awesome-gpt-6-3-astra/main/assets/previews/2131615128097309179.webp)](https://x.com/golovko_art/status/2131615128097309179)<br>**Pixel film · 624 frames** · [@golovko_art](https://x.com/golovko_art/status/2131615128097309179) | [![Glass piano · Blender](https://raw.githubusercontent.com/VibeClip/awesome-gpt-6-3-astra/main/assets/previews/2131573789582631280.webp)](https://x.com/MrTacticalX/status/2131573789582631280)<br>**Glass piano · Blender** · [@MrTacticalX](https://x.com/MrTacticalX/status/2131573789582631280) |
| [![Chongqing in a twistable cube](https://raw.githubusercontent.com/VibeClip/awesome-gpt-6-3-astra/main/assets/previews/2131479165413245259.webp)](https://x.com/mylifcc/status/2131479165413245259)<br>**Chongqing in a twistable cube** · [@mylifcc](https://x.com/mylifcc/status/2131479165413245259) | [![Inside an immune cell](https://raw.githubusercontent.com/VibeClip/awesome-gpt-6-3-astra/main/assets/previews/2131562578136662109.webp)](https://x.com/UniverseIce/status/2131562578136662109)<br>**Inside an immune cell** · [@UniverseIce](https://x.com/UniverseIce/status/2131562578136662109) |

[Animation previews via VibeClip](https://github.com/VibeClip/awesome-gpt-6-3-astra) · [Credits and licensing](media/)

The prompts here are original exercises. The showcase below pairs independent tools with practice briefs. Model attribution comes from the creators linked above.

## Studios


Each studio pairs six open-source projects with an original build brief and a follow-up test.

| № | Studio | First assignment | Library |
|---|---|---|---|
| 01 | [Games](showcase/games/) | Build a playable loop | [Prompts](prompt-library/games.md) |
| 02 | [3D Worlds](showcase/3d-worlds/) | Stage a camera move | [Prompts](prompt-library/3d-worlds.md) |
| 03 | [Shaders](showcase/shaders/) | Design a real-time material | [Prompts](prompt-library/shaders.md) |
| 04 | [Motion Design](showcase/motion-design/) | Choreograph a title sequence | [Prompts](prompt-library/motion-design.md) |
| 05 | [Video Editing](showcase/video-editing/) | Assemble a clean cut | [Prompts](prompt-library/video-editing.md) |
| 06 | [AI Filmmaking](showcase/ai-filmmaking/) | Plan a continuous sequence | [Prompts](prompt-library/ai-filmmaking.md) |
| 07 | [Creative Websites](showcase/creative-websites/) | Direct a scroll narrative | [Prompts](prompt-library/creative-websites.md) |
| 08 | [UI Design](showcase/ui-design/) | Prototype a responsive control | [Prompts](prompt-library/ui-design.md) |
| 09 | [Simulations](showcase/simulations/) | Build a stable simulation | [Prompts](prompt-library/simulations.md) |
| 10 | [Computer Vision](showcase/computer-vision/) | Measure motion in footage | [Prompts](prompt-library/computer-vision.md) |
| 11 | [Audio](showcase/audio/) | Build a reactive instrument | [Prompts](prompt-library/audio.md) |
| 12 | [Data Visualization](showcase/data-visualization/) | Tell a story with data | [Prompts](prompt-library/data-visualization.md) |
| 13 | [Agents](showcase/agents/) | Design an inspectable agent | [Prompts](prompt-library/agents.md) |
| 14 | [Developer Tools](showcase/developer-tools/) | Ship a small utility | [Prompts](prompt-library/developer-tools.md) |
| 15 | [Experimental](showcase/experimental/) | Prototype an interaction | [Prompts](prompt-library/experimental.md) |
| 16 | [Content Creation](showcase/content-creation/) | Package a social visual | [Prompts](prompt-library/content-creation.md) |

[10 offline starters](starter-kits/) · [115 Three.js references](gallery/)

## Production shelf

| Learn | Build | Review |
|---|---|---|
| [Astra playbook](astra-playbook/) | [20 workflows](workflows/) | [24 field notes](docs/) |
| [52 practical tricks](tricks/) | [21 MCP entries](mcp-servers/) | [Visual comparison](before-after/) |
| [96 project references](awesome-repos/) | [Asset sources](free-assets/) | [Benchmark protocol](benchmarks/) |

---

Curated by [@monokern](https://x.com/monokern) · Independent community toolkit · [Contribute](CONTRIBUTING.md) · [Roadmap](ROADMAP.md) · [Credits](media/)
