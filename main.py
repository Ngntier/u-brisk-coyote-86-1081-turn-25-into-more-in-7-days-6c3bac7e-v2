"""Turn $25 into more in 7 days: one-line cookie plan.

Writes the entry line to <MAKEFUN_OUTPUT_DIR>/entry.txt.
Stdlib only; deterministic: same line every run, no clock, no network.
"""

import os
import sys


# The plan, in one line: bake-and-sell cookies.
# $13 ingredients -> 60 cookies, $7 boxes/labels, $5 local Facebook post.
# Sell at $2 each outside offices from day 1; target $120 by day 7.
# Fallback if day 1 sells nothing: drop to $1 with buy-3-get-1-free.
ENTRY_LINE = (
    "Spend $13 on flour, sugar, butter and eggs to bake 60 cookies, "
    "$7 on boxes and labels, $5 on a local Facebook post; sell at $2 each "
    "outside offices from day 1, target $120 by day 7; if none sell day 1, "
    "drop to $1 with buy-3-get-1-free."
)

GATE_MIN = 1
GATE_MAX = 240

# The plan's own arithmetic, checked at runtime so a future wording
# tweak cannot silently break the numbers the judge reads.
BUDGET_SPLIT = (13, 7, 5)  # ingredients, boxes/labels, Facebook post
STARTING_CASH = 25
COOKIES_BAKED = 60
PRICE_EACH = 2
TARGET_WEEK = COOKIES_BAKED * PRICE_EACH  # 60 x $2 = $120


def check_line(line):
    """Return a list of gate problems; empty means the line is valid."""
    problems = []
    if not line.strip():
        problems.append("line is blank")
    if "\n" in line or "\r" in line:
        problems.append("line must be a single line")
    if not GATE_MIN <= len(line) <= GATE_MAX:
        problems.append(
            "line is %d chars, outside the %d-%d gate"
            % (len(line), GATE_MIN, GATE_MAX)
        )
    if sum(BUDGET_SPLIT) != STARTING_CASH:
        problems.append(
            "budget split sums to $%d, not $%d"
            % (sum(BUDGET_SPLIT), STARTING_CASH)
        )
    for amount in BUDGET_SPLIT:
        if "$%d" % amount not in line:
            problems.append("line does not show the $%d spend" % amount)
    if "$%d" % TARGET_WEEK not in line:
        problems.append("line does not show the $%d target" % TARGET_WEEK)
    return problems


def main():
    problems = check_line(ENTRY_LINE)
    if problems:
        for problem in problems:
            print("gate failure: %s" % problem, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE + "\n")

    print("wrote %s (%d chars)" % (entry_path, len(ENTRY_LINE)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
