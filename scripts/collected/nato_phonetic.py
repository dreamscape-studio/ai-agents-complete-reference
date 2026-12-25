#!/usr/bin/env python3
# nato_phonetic.py
# Source: lucasayres/python-tools (tools/nato.py)
# Author: Lucas Ayres
# Licence: MIT
# Source URL: https://github.com/lucasayres/python-tools/blob/HEAD/tools/nato.py
# Usage: python3 nato_phonetic.py 'abc 123'
# Adaptation: Argument-based version of the source file-based converter.
# Safety: local files/arguments only; prints to stdout, writes nothing,
# deletes nothing, uses no network, asks for no secrets. Standard library only.

import argparse
WORDS = dict(a="Alpha",b="Bravo",c="Charlie",d="Delta",e="Echo",f="Foxtrot",
             g="Golf",h="Hotel",i="India",j="Juliet",k="Kilo",l="Lima",m="Mike",
             n="November",o="Oscar",p="Papa",q="Quebec",r="Romeo",s="Sierra",
             t="Tango",u="Uniform",v="Victor",w="Whiskey",x="X-ray",y="Yankee",z="Zulu")
def main():
    p = argparse.ArgumentParser(description="Spell text in the NATO phonetic alphabet.")
    p.add_argument("text", nargs="+"); a = p.parse_args()
    out = []
    for ch in " ".join(a.text).lower():
        out.append(WORDS.get(ch, ch))
    print(" ".join(out))
if __name__ == "__main__":
    main()
