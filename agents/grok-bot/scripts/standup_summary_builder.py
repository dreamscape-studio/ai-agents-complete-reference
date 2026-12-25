"""Build a weekly Bot standup summary from JSON logs."""
import argparse, json, sys
def main():
    p=argparse.ArgumentParser(description="Summarise JSON entries: [{bot,completed,blocked,unsure}] as Markdown.")
    p.add_argument("json_file")
    a=p.parse_args(); entries=json.load(open(a.json_file,encoding="utf-8"))
    print("# Weekly Bot standup\n")
    for e in entries:
        print(f"## {e['bot']}\n- Completed: {e.get('completed','-')}\n- Blocked: {e.get('blocked','-')}\n- Unsure: {e.get('unsure','-')}\n")
    print("Review standing approvals, new connections, and usage pool pressure before closing.")
    return 0
if __name__=="__main__": sys.exit(main())
