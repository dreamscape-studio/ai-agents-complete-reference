"""Validate a routine spec Markdown file contains the required sections."""
import argparse, sys
REQUIRED=["trigger","schedule","inputs","steps","exception","stop","approval","evidence"]
def main():
    p=argparse.ArgumentParser(description="Check a routine specification mentions trigger, inputs, exceptions, stop conditions, approval, and evidence.")
    p.add_argument("spec_file")
    a=p.parse_args(); text=open(a.spec_file,encoding="utf-8").read().lower()
    missing=[k for k in REQUIRED if k not in text]
    for k in REQUIRED: print(f"{'OK     ' if k not in missing else 'MISSING'} {k}")
    if missing: print("Add the missing sections before teaching this routine."); return 1
    print("Routine spec covers the required sections.")
    return 0
if __name__=="__main__": sys.exit(main())
