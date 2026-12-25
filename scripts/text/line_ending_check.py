#!/usr/bin/env python3
# line_ending_check.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 line_ending_check.py FILE [FILE ...]
# Safety: local files only; sends nothing externally, deletes nothing, asks for no secrets.
import argparse
def main():
    p=argparse.ArgumentParser(description="Report CRLF / LF / CR line endings per file.")
    p.add_argument("files",nargs="+"); a=p.parse_args()
    for path in a.files:
        data=open(path,"rb").read(); crlf=data.count(b"\r\n")
        lf=data.count(b"\n")-crlf; cr=data.count(b"\r")-crlf
        print(f"{path}\tCRLF={crlf} LF={lf} CR={cr}")
if __name__=="__main__": main()
