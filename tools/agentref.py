#!/usr/bin/env python3
"""agentref — search and install from AI Agents - Complete - Reference.

Usage:
  python3 tools/agentref.py search invoice [--type skills] [--limit 20]
  python3 tools/agentref.py agents
  python3 tools/agentref.py compare [--agent instinct]
  python3 tools/agentref.py install instinct --target ./agent-skills [--force]
  python3 tools/agentref.py install instinct --target ./agent-skills --remote

Local mode reads catalog.json and data/agents.json from the repository
checkout. Remote mode fetches the same files and skill files from GitHub
raw content. The installer copies only SKILL.md skill folders and never
overwrites existing files unless --force is given.
"""
import argparse
import json
import pathlib
import shutil
import sys
import time
import urllib.request

RAW = "https://raw.githubusercontent.com/dreamscape-studio/ai-agents-complete-reference/main"
ROOT = pathlib.Path(__file__).resolve().parent.parent


def fetch(url):
    last = None
    for attempt in range(5):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "agentref"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read()
        except Exception as exc:  # transient CDN limits: back off and retry
            last = exc
            time.sleep(2 * (attempt + 1))
    raise last


def load_json(rel, remote):
    if remote:
        return json.loads(fetch(f"{RAW}/{rel}").decode("utf-8"))
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def cmd_search(args):
    catalog = load_json("catalog.json", args.remote)
    q = args.query.lower()
    hits = [i for i in catalog["items"]
            if q in (i["title"] + " " + i["description"] + " " + i["path"]).lower()
            and (not args.type or i["type"] == args.type)]
    for i in hits[:args.limit]:
        print(f"{i['type']:16} {i['title']}  ->  {i['path']}")
    print(f"{len(hits)} match(es), showing {min(len(hits), args.limit)}")
    return 0


def cmd_agents(args):
    data = load_json("data/agents.json", args.remote)
    for a in data["agents"]:
        print(f"{a['slug']:16} {a['name']:16} {a['skill_count']:3} skills  "
              f"{a['reference_files']} reference files  checked {a['checked']}")
    print(f"{data['count']} agent references")
    return 0


def cmd_compare(args):
    data = load_json("data/agents.json", args.remote)
    rows = [a for a in data["agents"] if not args.agent or a["slug"] == args.agent]
    if not rows:
        print(f"unknown agent: {args.agent}", file=sys.stderr)
        return 2
    for a in rows:
        price = "; ".join(a["pricing_snapshot"]) or "NOT VERIFIED"
        print(f"{a['name']} ({a['slug']}, checked {a['checked']})")
        print(f"  type:    {a['type']}")
        print(f"  pricing: {price}")
        for limit in a["documented_limits"][:3]:
            print(f"  limit:   {limit}")
    return 0


def cmd_install(args):
    data = load_json("data/agents.json", args.remote)
    agent = next((a for a in data["agents"] if a["slug"] == args.agent), None)
    if agent is None:
        print(f"unknown agent: {args.agent} (run: agentref agents)", file=sys.stderr)
        return 2
    target = pathlib.Path(args.target)
    installed, skipped = [], []
    for skill in agent["skills"]:
        dest = target / args.agent / skill / "SKILL.md"
        if dest.exists() and not args.force:
            skipped.append(skill)
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        if args.remote:
            url = f"{RAW}/agents/{args.agent}/skills/{skill}/SKILL.md"
            dest.write_bytes(fetch(url))
        else:
            shutil.copyfile(ROOT / "agents" / args.agent / "skills" / skill / "SKILL.md", dest)
        installed.append(skill)
    manifest = {"agent": args.agent, "name": agent["name"], "checked": agent["checked"],
                "installed": installed, "skipped_existing": skipped}
    target.mkdir(parents=True, exist_ok=True)
    (target / f"{args.agent}-pack-manifest.json").write_text(json.dumps(manifest, indent=1) + "\n")
    print(f"installed {len(installed)} skill(s) for {agent['name']} into {target / args.agent}")
    if skipped:
        print(f"skipped {len(skipped)} existing skill(s); use --force to overwrite")
    return 0


def cmd_install_usecase(args):
    data = load_json("data/api/use-case-packs.json", args.remote)
    pack = next((p for p in data["packs"] if p["slug"] == args.pack), None)
    if pack is None:
        print(f"unknown use-case pack: {args.pack}", file=sys.stderr)
        return 2
    target = pathlib.Path(args.target)
    installed, skipped = [], []
    for entry in pack["skills"]:
        dest = target / args.pack / entry["agent"] / entry["skill"] / "SKILL.md"
        if dest.exists() and not args.force:
            skipped.append(entry["skill"])
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        if args.remote:
            dest.write_bytes(fetch(f"{RAW}/{entry['path']}"))
        else:
            shutil.copyfile(ROOT / entry["path"], dest)
        installed.append(entry["skill"])
    target.mkdir(parents=True, exist_ok=True)
    (target / f"{args.pack}-usecase-manifest.json").write_text(
        json.dumps({"pack": args.pack, "installed": installed, "skipped_existing": skipped}, indent=1) + "\n")
    print(f"installed {len(installed)} skill(s) from use-case pack {pack['title']} into {target / args.pack}")
    if skipped:
        print(f"skipped {len(skipped)} existing skill(s); use --force to overwrite")
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(prog="agentref", description=__doc__.splitlines()[0])
    p.add_argument("--remote", action="store_true", help="fetch from GitHub instead of the local checkout")
    sub = p.add_subparsers(dest="cmd", required=True)
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--remote", action="store_true", default=__import__("argparse").SUPPRESS, help="fetch from GitHub instead of the local checkout")
    s = sub.add_parser("search", parents=[common], help="search the full catalog")
    s.add_argument("query"); s.add_argument("--type"); s.add_argument("--limit", type=int, default=20)
    s.set_defaults(fn=cmd_search)
    sub.add_parser("agents", parents=[common], help="list agent references and packs").set_defaults(fn=cmd_agents)
    c = sub.add_parser("compare", parents=[common], help="pricing and limits snapshot")
    c.add_argument("--agent"); c.set_defaults(fn=cmd_compare)
    i = sub.add_parser("install", parents=[common], help="install one agent skill pack")
    i.add_argument("agent"); i.add_argument("--target", default="./agent-skills")
    i.add_argument("--force", action="store_true"); i.set_defaults(fn=cmd_install)
    u = sub.add_parser("install-usecase", parents=[common], help="install one use-case pack")
    u.add_argument("pack"); u.add_argument("--target", default="./agent-skills")
    u.add_argument("--force", action="store_true"); u.set_defaults(fn=cmd_install_usecase)
    args = p.parse_args(argv)
    return args.fn(args)


if __name__ == "__main__":
    raise SystemExit(main())
