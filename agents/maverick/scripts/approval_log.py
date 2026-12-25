#!/usr/bin/env python3
"""Record Maverick approval decisions to a CSV you control.

Original helper for the Maverick reference. Standard library only;
no network access, no credentials, nothing destructive.
"""
import argparse
import csv
import io
import sys
from datetime import date, datetime, timedelta


def run(args):
    """Append a dated approve/decline row with action, recipient and amount."""
    name = "approval_log.py"
    if name == "approval_log.py":
        out = io.StringIO(); w = csv.writer(out)
        w.writerow([args.date, args.decision, args.action, args.recipient, args.amount])
        print(out.getvalue().strip())
    elif name == "task_budget.py":
        remaining = args.allowance - args.used
        per_day = remaining / args.days_left if args.days_left else 0
        print(f"Remaining tasks: {remaining}; pace: {per_day:.1f} per day over {args.days_left} days")
    elif name == "cost_per_task.py":
        print(f"Cost per task: {args.price / args.tasks:.4f} (price {args.price}, tasks {args.tasks})")
    elif name == "connected_apps.py":
        apps = [a.strip() for a in args.apps.split(",") if a.strip()]
        print(f"Connected apps: {len(apps)} of {args.cap} cap; slots left: {args.cap - len(apps)}")
        if len(apps) >= args.cap - 2:
            print("Warning: near the connected-app cap; consider disconnecting unused apps.")
    elif name == "group_date_poll.py":
        tally = {}
        for line in args.votes.split(";"):
            if ":" not in line: continue
            _, dates = line.split(":", 1)
            for d in dates.split(","):
                d = d.strip()
                if d: tally[d] = tally.get(d, 0) + 1
        for d in sorted(tally, key=lambda k: (-tally[k], k)):
            print(f"{d}: {tally[d]} available")
    elif name == "subscription_tracker.py":
        total = 0.0; soon = []
        today = date.today()
        for item in args.items.split(";"):
            parts = [p.strip() for p in item.split(",")]
            if len(parts) != 3: continue
            name_, amount, renewal = parts
            total += float(amount)
            days = (date.fromisoformat(renewal) - today).days
            if 0 <= days <= args.within:
                soon.append(f"{name_} renews in {days} days ({amount})")
        print(f"Total monthly subscriptions: {total:.2f}")
        for s in soon: print("Soon:", s)
    elif name == "typo_diff.py":
        a, b = args.original.split(), args.corrected.split()
        for i in range(max(len(a), len(b))):
            x = a[i] if i < len(a) else "-"
            y = b[i] if i < len(b) else "-"
            if x != y: print(f"word {i + 1}: {x!r} -> {y!r}")
        print("Review complete.")
    elif name == "reminder_parser.py":
        when = datetime.strptime(args.line[:16], "%Y-%m-%d %H:%M")
        print(f"Reminder at {when.isoformat()}: {args.line[17:].strip()}")
    elif name == "approval_checklist.py":
        for item in ["Recipient exactly who I intend", "Exact wording or item read",
                     "Date, time and time zone correct", "Amount and currency within ceiling",
                     "I know how to undo this"]:
            print("[ ]", item)
    elif name == "integration_inventory.py":
        counts = {}
        for row in csv.reader(io.StringIO(args.csv)):
            if len(row) >= 2:
                counts[row[1].strip()] = counts.get(row[1].strip(), 0) + 1
        for k in sorted(counts): print(f"{k}: {counts[k]}")
    elif name == "renewal_deadline.py":
        end = datetime.fromisoformat(args.cycle_end)
        print("Cancel by:", (end - timedelta(hours=24)).isoformat())
    elif name == "follow_up_schedule.py":
        start = date.fromisoformat(args.start); stop = date.fromisoformat(args.stop)
        d = start
        while d <= stop:
            print(d.isoformat()); d += timedelta(days=args.every)
    elif name == "memory_register.py":
        for entry in args.entries.split(";"):
            if entry.strip(): print(f"- {args.today}: {entry.strip()}")
    elif name == "group_decision.py":
        print(f"# Group decision\n\nOptions: {args.options}\nChosen: {args.chosen}\nApproved by: {args.approver}")
    elif name == "booking_record.py":
        print(f"# Booking\n\nProvider: {args.provider}\nDates: {args.dates}\nTotal: {args.total}\nCancellation: {args.cancellation}")
    elif name == "weekly_review.py":
        total = args.approved + args.declined
        rate = (args.approved / total * 100) if total else 0
        print(f"Tasks: {args.tasks}; approvals: {args.approved}; declines: {args.declined}; approval rate: {rate:.0f}%")
    elif name == "quiet_hours.py":
        def mins(t): h, m = t.split(":"); return int(h) * 60 + int(m)
        now, start, end = mins(args.time), mins(args.start), mins(args.end)
        inside = start <= now < end if start < end else (now >= start or now < end)
        print("Quiet hours: yes" if inside else "Quiet hours: no")
    elif name == "prompt_builder.py":
        print(f"Before sending, booking or paying, show me exact details and wait for my yes. "
              f"Payment ceiling: {args.ceiling}. Slow-lane recipients: {args.slow_lane}. "
              f"My time zone: {args.timezone}. Drafts and summaries never need approval.")
    elif name == "exposure_map.py":
        for label, value in [("apps", args.apps), ("group chats", args.groups), ("memory entries", args.memory)]:
            items = [x for x in value.split(",") if x.strip()]
            print(f"{label}: {len(items)}")
    elif name == "exit_checklist.py":
        for item in ["Disconnect every connected app", "Export approval and booking confirmations",
                     "Remove Maverick from group chats", "Request deletion via contact@usemaverick.io",
                     "Cancel auto-renewal at least 24 hours before cycle end"]:
            print("[ ]", item)
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="Record Maverick approval decisions to a CSV you control")
    parser.add_argument("--date", default=str(date.today()))
    parser.add_argument("--decision", choices=['approve','decline'], required=True)
    parser.add_argument("--action", required=True)
    parser.add_argument("--recipient", default='')
    parser.add_argument("--amount", default='')
    args = parser.parse_args(argv)
    return run(args)


if __name__ == "__main__":
    sys.exit(main())
