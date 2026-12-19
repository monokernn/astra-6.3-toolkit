"""Rebuild the portable Astra Router index from repository Markdown."""
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent

# Each line maps one skill to its studio and common user vocabulary.
ROUTES = """
games-prototype games game games gaming racing kart platformer playable godot phaser racer drift игр* гонк* гоноч* платформер*
3d-worlds-prototype 3d-worlds 3d blender flythrough orbit threejs gltf webgl блендер* пролет* облёт* облет*
shaders-prototype shaders shader shaders glsl material reflections refraction rain neon шейдер* отражен* дожд* неон*
motion-design-prototype motion-design motion animation animate typography gsap remotion анимац* моушен* типограф*
video-editing-prototype video-editing edit editing video ffmpeg trailer montage clip cuts монтаж* видео ролик* нарез* трейлер*
ai-filmmaking-prototype ai-filmmaking storyboard cinematography filmmaking seedance film раскадров* кино* фильм*
creative-websites-prototype creative-websites website site landing portfolio webpage сайт* лендинг* портфолио
ui-design-prototype ui-design ui ux interface dialog modal dashboard responsive интерфейс* дашборд* адаптив*
simulations-prototype simulations simulation simulate physics cloth fluid collision физик* симуляц* столкнов*
computer-vision-prototype computer-vision opencv vision tracking pose mediapipe трекинг* отслеж*
audio-prototype audio music synth instrument audio sound музык* синтезатор* звук*
data-visualization-prototype data-visualization data chart graph d3 visualisation visualization график* диаграмм* визуализац*
agents-prototype agents agent agents agentic mcp handoff агент* автоматизац*
developer-tools-prototype developer-tools cli utility desktop editor electron tauri утилит* редактор*
experimental-prototype experimental experimental experiment generative gesture эксперимент* жест*
content-creation-prototype content-creation thumbnail carousel poster slides infographic social карусел* постер* слайд* обложк*
camera-path 3d-worlds camera dolly keyframes flythrough камер* пролет* траектор*
contact-sheet video-editing contact-sheet thumbnails keyframes storyboard раскадров* контактный
subtitle-layout video-editing subtitles captions srt subtitle caption субтитр*
beat-cuts video-editing beat beats rhythm rhythmic бит биты ритм*
alpha-check video-editing halo alpha transparent matte альфа прозрачн*
loop-seam motion-design loop seamless seam looping зацикл* шов бесшов*
glow-pass shaders glow bloom neon свечение неон*
mesh-budget 3d-worlds meshes polygons lod instancing полиго* оптимизац*
texture-audit 3d-worlds textures texture vram текстур*
light-study 3d-worlds lighting shadows sunlight освещен* свет тени
physics-replay games replay desync collision collisions reproducible столкнов* реплей* рассинхрон*
level-seed games procedural levels dungeon seed процедурн* уровн*
sprite-atlas games sprite sprites atlas спрайт* атлас*
scroll-story creative-websites scroll scrolling parallax скролл* прокрутк* параллакс*
focus-audit ui-design accessibility keyboard focus a11y клавиатур* фокус* доступност*
type-scale ui-design fonts font typography responsive шрифт* типограф*
waveform-peaks audio waveform peaks волнов* осциллограмм*
audio-sync audio sync drift latency lip-sync синхрон* рассинхрон* задержк*
chart-audit data-visualization chart charts outliers axes диаграмм* график*
track-overlay computer-vision tracking trajectory overlay трекинг* траектор*
frame-diff ui-design screenshots screenshot diff regression pixels скриншот* регресси*
tool-fixture agents fixture fixtures mock mocks retries timeout offline мок* таймаут* офлайн
poster-crop content-creation crop vertical aspect 9:16 кадрирован* вертикал*
release-check developer-tools release publish launch preflight релиз* публикац*
"""


def read(path):
    return (ROOT / path).read_text(encoding="utf-8").strip()


def build():
    skills = {}
    studios = {}
    for line in ROUTES.strip().splitlines():
        name, studio, *tags = line.split()
        instructions = read(f"skills/{name}/SKILL.md").split("---", 2)[2].strip()
        skills[name] = dict(studio=studio, tags=tags, instructions=instructions)
        if studio in studios:
            continue
        sections = read(f"prompt-library/{studio}.md").split("\n## ")[1:]
        examples = []
        for section in sections:
            title = section.splitlines()[0]
            url = re.search(r"\((https://github.com/[^)]+)\)", section)[1]
            build_prompt, review = re.findall(r"```text\n(.*?)\n```", section, re.S)
            examples.append(dict(title=title, url=url, build=build_prompt, review=review))
        studios[studio] = examples

    workflows = {}
    for section in read("workflows/README.md").split("\n### ")[1:]:
        heading, body = section.split("\n", 1)
        match = re.search(r"showcase/([^/]+)/", heading)
        key = match[1] if match else heading.split(" · ")[1]
        workflows[key] = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", body.split("\n## ")[0]).strip()

    servers = re.findall(r"^- \[.*?\]\((.*?)\) — (.*)$", read("mcp-servers/README.md"), re.M)
    refs = re.findall(r"\*\*(.*?)\*\* · \[@.*?\]\((https://x.com/[^)]+)\)", read("README.md"))
    catalog = dict(skills=skills, studios=studios, workflows=workflows, servers=servers, references=refs)
    if set(skills) != {p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")}:
        raise ValueError("Update ROUTES for the current skill folders")
    target = ROOT / "astra-router/resources.json"
    target.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build()
