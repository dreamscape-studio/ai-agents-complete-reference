#!/usr/bin/env python3
# Errand cost estimator - Estimate time saved by delegating an errand, net of briefing and checking.
# Original helper for the Instinct reference. Python 3 standard library only;
# no network, no credentials, no destructive actions. Run with --help for usage.
import argparse, sys
def main():
    p = argparse.ArgumentParser(description="Estimate monthly time and value saved by delegating an errand to Instinct.")
    p.add_argument("--minutes", type=float, required=True, help="Minutes the errand takes you, including hold queues")
    p.add_argument("--approval-minutes", type=float, default=4, help="Minutes to brief and check evidence (default 4)")
    p.add_argument("--frequency-month", type=float, default=4, help="Times per month the errand occurs")
    p.add_argument("--hourly-rate", type=float, default=0, help="Optional value of your hour, for a money estimate")
    a = p.parse_args()
    saved_each = a.minutes - a.approval_minutes
    saved_month = saved_each * a.frequency_month
    print(f"Time per errand yourself: {a.minutes:.0f} min; briefing/checking: {a.approval_minutes:.0f} min")
    print(f"Saved per errand: {saved_each:.0f} min; per month: {saved_month:.0f} min ({saved_month/60:.1f} hours)")
    if a.hourly_rate: print(f"Value of time saved per month: {saved_month/60*a.hourly_rate:.2f}")
    print("Note: Instinct is currently $0 per its terms; purchases and carrier charges still apply.")
    if saved_each <= 0: print("Verdict: delegation saves no time here; do it yourself or simplify the brief.")
    else: print("Verdict: delegation pays in time; keep the approval gate sized to the error cost.")
    return 0
if __name__ == "__main__": sys.exit(main())
