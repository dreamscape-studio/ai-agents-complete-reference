"""Generate a Bot scope card in Markdown."""
import argparse, sys
def main():
    p=argparse.ArgumentParser(description="Print a scope card for a named Bot.")
    p.add_argument("--name",required=True); p.add_argument("--job",required=True)
    p.add_argument("--audience",default="me"); p.add_argument("--owner",required=True)
    p.add_argument("--never",action="append",default=[],help="repeatable forbidden action")
    p.add_argument("--ask-first",action="append",default=["send external messages","spend money","change account settings"])
    a=p.parse_args()
    print(f"# Bot scope card: {a.name}\n\n- Job: {a.job}\n- Serves: {a.audience}\n- Owner: {a.owner}")
    print("- Must ask allow once before: "+", ".join(a.ask_first))
    print("- Never allowed: "+(", ".join(a.never) if a.never else "to be defined"))
    print("- Note: all personal Bots share one cloud computer, files, and sign-ins.")
    return 0
if __name__=="__main__": sys.exit(main())
