#!/usr/bin/env python3
"""List a zip export's contents without extracting it."""
import argparse,sys

import zipfile
def main():
    p=argparse.ArgumentParser(description="Inventory a zip export (names and sizes) without extracting.")
    p.add_argument("zipfile"); a=p.parse_args(); total=0
    with zipfile.ZipFile(a.zipfile) as z:
        for info in z.infolist():
            print(f"{info.file_size:>10}  {info.filename}"); total+=info.file_size
        print(f"entries={len(z.infolist())} uncompressed_bytes={total}",file=sys.stderr)
if __name__=="__main__": main()
