#!/usr/bin/env python3
"""Original MIT utility for Open Interpreter users: checklist print.

Usage: python3 checklist_print.py [file]  (reads stdin when no file is given)
No network, no dependencies. Part of the unofficial Open Interpreter reference,
checked 2026-12-27; it does not connect to Open Interpreter itself.
"""
import sys, pathlib, hashlib, json, csv, io, re, datetime

def read():
    if len(sys.argv) > 1:
        return pathlib.Path(sys.argv[1]).read_text(errors="ignore")
    return sys.stdin.read()

def main():
    text = read(); lines = text.splitlines(); name = "checklist_print"
    if name == "word_count": print(len(text.split()), "words,", len(lines), "lines")
    elif name == "json_validate":
        try: json.loads(text); print("valid JSON")
        except Exception as e: print("invalid JSON:", e); return 1
    elif name == "csv_summary":
        rows = list(csv.reader(io.StringIO(text))); print(len(rows), "rows;", len(rows[0]) if rows else 0, "columns")
    elif name == "date_diff":
        d = [datetime.date.fromisoformat(x.strip()) for x in lines if x.strip()]
        print((d[1]-d[0]).days, "days") if len(d) > 1 else print("give two ISO dates")
    elif name == "slugify_lines":
        for l in lines: print(re.sub(r"[^a-z0-9]+", "-", l.lower()).strip("-"))
    elif name == "checklist_print":
        for l in lines: print("[ ]", l)
    elif name == "file_hash": print(hashlib.sha256(text.encode()).hexdigest())
    elif name == "dedupe_lines":
        seen = set()
        for l in lines:
            if l not in seen: seen.add(l); print(l)
    elif name == "sort_lines": print("\n".join(sorted(lines)))
    elif name == "grep_lines":
        pat = sys.argv[2] if len(sys.argv) > 2 else ""
        for l in lines:
            if pat.lower() in l.lower(): print(l)
    elif name == "line_count": print(len(lines))
    elif name == "json_keys":
        d = json.loads(text); print("\n".join(sorted(d)) if isinstance(d, dict) else type(d).__name__)
    elif name == "csv_columns":
        rows = list(csv.reader(io.StringIO(text))); print(", ".join(rows[0]) if rows else "empty")
    elif name == "text_stats":
        print(len(text), "chars;", len(text.split()), "words;", text.count(". "), "sentences approx")
    elif name == "todo_scan":
        for i, l in enumerate(lines, 1):
            if "TODO" in l or "FIXME" in l: print(i, l.strip())
    elif name == "link_extract":
        for m in re.findall(r"https?://[^\s)]+", text): print(m)
    elif name == "heading_list":
        for l in lines:
            if l.startswith("#"): print(l)
    elif name == "size_report": print(len(text.encode()), "bytes")
    elif name == "name_clean":
        for l in lines: print(re.sub(r"\s+", "-", l.strip().lower()))
    elif name == "log_tail": print("\n".join(lines[-20:]))
    return 0

if __name__ == "__main__":
    sys.exit(main())
