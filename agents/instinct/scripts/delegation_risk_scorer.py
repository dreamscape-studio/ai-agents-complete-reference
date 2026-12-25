#!/usr/bin/env python3
# Delegation risk scorer - Score an errand's risk and get the right approval gate.
# Original helper for the Instinct reference. Python 3 standard library only;
# no network, no credentials, no destructive actions. Run with --help for usage.
import argparse, sys
def main():
    p = argparse.ArgumentParser(description="Score delegation risk and recommend an approval gate for Instinct.")
    p.add_argument("--amount", type=float, default=0, help="Money that could move")
    p.add_argument("--sends", action="store_true", help="Sends messages in your name")
    p.add_argument("--irreversible", action="store_true", help="Hard to undo (cancellation, non-refundable booking)")
    p.add_argument("--sensitive-data", action="store_true", help="Touches email, documents, or personal data")
    p.add_argument("--deadline-hours", type=float, default=72, help="Hours until the deadline")
    a = p.parse_args()
    score = 0; reasons = []
    if a.amount > 0: score += 2 if a.amount < 100 else 4; reasons.append(f"money moves ({a.amount:.2f})")
    if a.sends: score += 3; reasons.append("sends in your name")
    if a.irreversible: score += 4; reasons.append("irreversible step")
    if a.sensitive_data: score += 3; reasons.append("sensitive data involved")
    if a.deadline_hours < 4: score += 2; reasons.append("tight deadline")
    print(f"Risk score {score}/16" + (": " + ", ".join(reasons) if reasons else ": no risk factors flagged"))
    if score == 0: print("Gate: delegate freely with a report-back time.")
    elif score <= 5: print("Gate: delegate with approval before the flagged step.")
    elif score <= 9: print("Gate: prepare with Instinct, approve exact text/total, verify evidence yourself.")
    else: print("Gate: prepare only; execute the final step yourself.")
    return 0
if __name__ == "__main__": sys.exit(main())
