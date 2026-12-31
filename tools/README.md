# agentref CLI — search, compare, install

[Repository home](../README.md)

One dependency-free Python tool for the whole reference:

```bash
python3 tools/agentref.py search invoice --type skills
python3 tools/agentref.py agents
python3 tools/agentref.py compare --agent instinct
python3 tools/agentref.py install instinct --target ./agent-skills
```

No clone needed — fetch the tool and use remote mode:

```bash
curl -fsSL https://raw.githubusercontent.com/dreamscape-studio/ai-agents-complete-reference/main/tools/agentref.py -o agentref.py
python3 agentref.py install instinct --target ./agent-skills --remote
python3 agentref.py search invoice --remote
```

The installer copies only SKILL.md skill folders, never overwrites existing files unless `--force` is given, and writes a pack manifest next to the installed skills. Pricing output is a dated snapshot checked 2026-12-31 with NOT VERIFIED marked where unconfirmed; confirm before paying.

## More tools

```bash
python3 tools/agentref.py install-usecase inbox-zero --target ./agent-skills
python3 tools/skill_quality.py            # quality gate over every skill
python3 tools/cost_calculator.py --months 12 --seats 3 --budget 20
python3 tools/price_watch.py              # documented price-change detector
python3 tools/generate_graphics.py        # regenerate all repo graphics from measured counts
python3 tools/design_gate.py              # design/graphics gate
python3 tools/facts_gate.py check --root . --facts facts.json  # measured-facts gate
```
