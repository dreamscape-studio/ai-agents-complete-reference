#!/usr/bin/env python3
# common_port_lookup.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 common_port_lookup.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Look up a common TCP/UDP port from a built-in table (offline).

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path


def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

PORTS = {21:"FTP",22:"SSH",23:"Telnet",25:"SMTP",53:"DNS",67:"DHCP server",80:"HTTP",
110:"POP3",143:"IMAP",443:"HTTPS",465:"SMTPS",587:"SMTP submission",993:"IMAPS",995:"POP3S",
3306:"MySQL",3389:"RDP",5432:"PostgreSQL",6379:"Redis",8080:"HTTP alternate",8443:"HTTPS alternate",
27017:"MongoDB"}
def run(a):
    if not 0 <= a.port <= 65535:
        raise SystemExit("error: port must be 0-65535")
    return "%d: %s" % (a.port, PORTS.get(a.port, "(not in built-in table)"))

def main():
    p = argparse.ArgumentParser(description='Look up a common TCP/UDP port from a built-in table (offline).')
    p.add_argument("port", type=int, help="Port number, e.g. 443")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
