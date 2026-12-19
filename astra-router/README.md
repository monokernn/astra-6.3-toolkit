# Astra Router

[Install or try in Codex](../README.md#astra-router) · [Instructions](SKILL.md)

Copy this entire directory to `.agents/skills/astra-router` in a project for manual installation. A single skill carries a snapshot of the toolkit. Reinstall to update that snapshot.

From this folder, run:

```sh
python scripts/route.py "portfolio with scroll and keyboard access"
python scripts/route.py --context "vertical trailer with subtitles on the beat"
```

The Python helper matches English terms and common Russian keywords. It ranks skills by matched tags and favors explicit skill names. Codex can normalize other languages and trim the shortlist based on context. Use a short positive query for each deliverable. The helper does not interpret negation.

The compact view lists candidates. The expanded view includes selected instructions, upstream links, workflow steps and matching prompt text where available. Tools and MCP servers are suggestions. To request a plan only, say “pick resources only” in your Codex brief.

Maintainers can regenerate the bundled snapshot with `python build_router.py` from the repository root after changing Markdown or routing tags.
