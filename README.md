# workflow-automator-skill

Claude Skill: Converts plain-English workflow descriptions into multi-step agent pipelines.

## Install

```bash
pip install -r requirements.txt
cp .env.example .env
```

## Use as a Claude Skill

Copy this folder into your Claude skills dir (e.g. `~/.claude/skills/workflow-automator-skill`). Claude reads `SKILL.md` and invokes it when the task matches.

## Files
- `SKILL.md` — skill manifest
- implementation `.py` — working code
- `example.py` — runnable demo

Model: `claude-sonnet-4-20250514`.

## License

MIT
