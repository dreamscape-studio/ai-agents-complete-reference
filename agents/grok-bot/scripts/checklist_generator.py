"""Print a Grok Bot safety checklist for a chosen moment."""
import argparse, sys
LISTS={
"connect":["Task it enables named","Official sign-in flow, no password in chat","Narrowest scope chosen","Harmless test verified in source app","Revocation path recorded","Shared-login reach considered"],
"spend":["Total including fees shown","Exact item/date/recipient confirmed","Cancellation terms read","Inside monthly ceiling","Allow once, not allow always"],
"routine":["Written routine approved","Dry run matched manual result","Exception tested","Stop conditions stated","Draft-only first live runs","Pool cost considered"],
"weekly":["Evidence checked","Messages in your name reviewed","Standing grants still valid","New connections recorded","Pool pressure noted","One low-value item cut"],
"exit":["Tasks and routines exported","Confirmations saved outside service","Connectors and sessions revoked","Cancellation confirmed","Final files opened and verified"],
}
def main():
    p=argparse.ArgumentParser(description="Print a checklist as Markdown.")
    p.add_argument("topic",choices=sorted(LISTS))
    a=p.parse_args(); print(f"# Checklist: {a.topic}\n")
    for item in LISTS[a.topic]: print(f"- [ ] {item}")
    return 0
if __name__=="__main__": sys.exit(main())
