"""Select Astra Toolkit resources locally, using only the Python standard library."""
import argparse
import json
from pathlib import Path
import re
import sys

INDEX = Path(__file__).resolve().parents[1] / "resources.json"
ALIASES = {
    "гонки": "racing", "гоночную": "racing", "гоночная": "racing",
    "физикой": "physics", "ритм": "beat", "дрифт": "racing",
    "скейт": "skate", "дракон": "dragon", "трейлер": "trailer",
    "субтитры": "subtitles", "портфолио": "portfolio", "неоном": "neon",
    "субтитрами": "subtitles", "вертикальный": "vertical", "бит": "beat",
    "физика": "physics", "скроллом": "scroll", "скролл": "scroll",
}
CROSS = {
    "Reference to flythrough": {"flythrough", "пролет"},
    "Trailer to vertical short": {"trailer", "vertical", "9:16"},
    "Game to launch reel": {"game", "trailer", "reel"},
    "Interactive portfolio": {"portfolio", "scroll"},
}
STOP = set("the a an with in of to on for and from using me my build make create use".split())


def tokens(text):
    return set(re.findall(r"[\w]+(?:[:-]\w+)*", text.casefold().replace("three.js", "threejs"))) - STOP


def matches(words, tag):
    if tag.endswith("*"):
        return any(word.startswith(tag[:-1]) for word in words)
    return tag in words


def route(catalog, task, context):
    words = tokens(task)
    words.update(ALIASES[w] for w in list(words) if w in ALIASES)
    if words & {"racing", "racer", "гонки", "kart"} or matches(words, "гоноч*"):
        words.update(["game", "coastline"])
    if "game" in words and words & {"physics", "coastline"}:
        words.add("rapier")
    if words & {"beat", "subtitles", "captions", "trailer"}:
        words.add("video")
    if "portfolio" in words:
        words.add("website")

    skills = catalog["skills"]
    scores = {}
    for name, skill in skills.items():
        score = sum(matches(words, tag) for tag in skill["tags"])
        if name in words:
            score += 10
        if score:
            scores[name] = score
    if not scores:
        print("No matching skill. Try a medium or a concrete action, e.g. subtitles.")
        return
    selected = sorted(scores, key=scores.get, reverse=True)[:5]
    studios = list(dict.fromkeys(skills[name]["studio"] for name in selected))
    primary = studios[0]
    print("Skills    " + ", ".join(selected))
    workflow = primary
    for title, triggers in CROSS.items():
        if len(words & triggers) >= min(2, len(triggers)) or (title.startswith("Reference") and words & triggers):
            workflow = title
            break
    if "coastline" in words and "game" in words:
        workflow = "Night racing"
    print("Workflow  " + workflow)
    examples = [item for studio in studios for item in catalog["studios"][studio]]
    def relevance(item):
        project = item["url"].split("github.com/")[1].replace("-", " ")
        keywords = tokens(project + " " + item["title"]) - {"game", "tool", "examples", "3d", "local"}
        return len(words & keywords)
    ranked = sorted(examples, key=relevance, reverse=True)
    chosen = [item for item in ranked if relevance(item)][:2]
    if workflow == "Night racing":
        print("Prompt    Build one timed lap. Replay the same steering inputs on dry and wet roads.")
    elif "tool-fixture" in selected and "agents-prototype" in selected:
        print("Prompt    Replay a timeout, retry and malformed response offline.")
    elif not chosen:
        print("Prompts   prompt-library/" + primary + ".md")
        if context:
            print("Adapt one of these examples only if applicable:")
            for item in catalog["studios"][primary]:
                print(item["title"], item["url"])
    review = bool(words & {"review", "debug", "fix", "test", "audit", "проверь", "исправь"})
    for item in chosen:
        print("Tool      " + item["url"].split("github.com/")[1])
        if workflow != "Night racing":
            print("Prompt    " + item["title"])
    for title, url in catalog["references"]:
        if words & tokens(title):
            print("Demo      " + title + ("  " + url if context else ""))
    for url, purpose in catalog["servers"]:
        if words & (tokens(purpose + " " + url.split("github.com/")[1].replace("-", " ")) - {"server","mcp","github","time","toolkit","tools","modelcontextprotocol","tree","main","src","tests","testing","git"}):
            print("MCP       " + purpose + "  " + url)
    if context:
        steps = ("Block out one track. Tune grip and braking before dressing the scene. "
                 "Check chase camera visibility on tight turns. Add lighting where requested. "
                 "Compare lap times with a fixed input trace."
                 if workflow == "Night racing" else catalog["workflows"][workflow])
        print("\nWorkflow example\n" + steps)
        for item in chosen:
            print("\n" + item["url"])
            if workflow != "Night racing":
                print(item["review" if review else "build"])
        for name in selected:
            print("\n" + skills[name]["instructions"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--context", action="store_true", help="include selected instructions and prompts")
    parser.add_argument("task", nargs="+")
    args = parser.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    route(json.loads(INDEX.read_text(encoding="utf-8")), " ".join(args.task), args.context)
