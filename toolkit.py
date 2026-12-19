"""Browse local toolkit skills without dependencies or a network connection."""
from pathlib import Path
import argparse
import textwrap

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="?", default="", help="skill name or keyword")
    query = parser.parse_args().query.casefold()
    skills = Path(__file__).resolve().parent / "skills"
    hits = []
    for path in sorted(skills.glob("*/SKILL.md")):
        name = path.parent.name
        body = path.read_text(encoding="utf-8-sig").split("\n# ", 1)[1]
        title, _, rest = body.partition("\n")
        if query == name:
            print(name + "   /   " + title + "\n")
            for paragraph in rest.split("\n\n")[1:]:
                print(textwrap.fill(paragraph.replace("**", ""), 76))
                print()
            return
        if query in (name + " " + body).casefold():
            hits.append(f"{name:28} {title}")
    if not hits:
        parser.error("No match. Run without arguments to list all skills.")
    print("\n".join(hits))

if __name__ == "__main__":
    main()
