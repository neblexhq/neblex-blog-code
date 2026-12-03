"""Score any tool's answers against the answer key.

Usage:
    python score.py answers.csv [--key answer_key.csv]

answers.csv needs an "id" column and one column per question you answered:
account, level, phone, state, email_ok, plausible. Leave out questions your
tool doesn't answer. An empty cell, REVIEW or UNSURE counts as sent to review.
Where the key says UNSURE, the right answer is review.
"""
import csv
import sys
from collections import Counter

QUESTIONS = ["account", "level", "phone", "state", "email_ok", "plausible"]
REVIEW = {"", "REVIEW", "UNSURE"}


def outcome(want, got):
    want, got = want.strip(), got.strip()
    if got.upper() in REVIEW:
        return "right" if want.upper() in REVIEW else "review"
    return "right" if got == want else "wrong"


def main():
    args = sys.argv[1:]
    if not args or args[0].startswith("-"):
        sys.exit(__doc__)
    key_file = args[args.index("--key") + 1] if "--key" in args else "answer_key.csv"
    key = {row["id"]: row for row in csv.DictReader(open(key_file, newline=""))}
    rows = list(csv.DictReader(open(args[0], newline="")))
    asked = [q for q in QUESTIONS if q in rows[0]] if rows else []
    if not asked:
        sys.exit("No question columns found. Expected some of: " + ", ".join(QUESTIONS))

    totals = {q: Counter() for q in asked}
    misses = []
    for row in rows:
        if row["id"] not in key:
            print("skipped, not in the key:", row["id"])
            continue
        for q in asked:
            result = outcome(key[row["id"]][q], row[q])
            totals[q][result] += 1
            if result != "right":
                misses.append((row["id"], q, key[row["id"]][q], row[q] or "(empty)", result))

    print(f"{'question':<10} {'right':>6} {'wrong':>6} {'review':>7}")
    for q in asked:
        t = totals[q]
        print(f"{q:<10} {t['right']:>6} {t['wrong']:>6} {t['review']:>7}")
    all_ = sum(totals.values(), Counter())
    print(f"{'total':<10} {all_['right']:>6} {all_['wrong']:>6} {all_['review']:>7}")
    if misses:
        print("\nNot right (id, question, key, answer, outcome):")
        for m in misses:
            print("  " + " | ".join(m))


if __name__ == "__main__":
    main()
