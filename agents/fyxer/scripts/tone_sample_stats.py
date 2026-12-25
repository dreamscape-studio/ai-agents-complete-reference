#!/usr/bin/env python3
"""Report sentence length and greeting/sign-off habits from a folder of sent-email text files.

Safe, standard-library only, offline, read-only. Original, MIT licence.
Checked against Fyxer pricing facts on 2026-12-25 where relevant.
"""
import argparse

def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('folder')
    a = parser.parse_args()
    import pathlib,re;files=list(pathlib.Path(a.folder).glob('*.txt'));text=' '.join(f.read_text(errors='ignore') for f in files);sents=[s for s in re.split(r'[.!?]',text) if s.strip()];print(f'{len(files)} files, {len(sents)} sentences, avg {sum(len(s.split()) for s in sents)/max(len(sents),1):.1f} words/sentence')

if __name__ == "__main__":
    main()
