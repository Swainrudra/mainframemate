"""Day 1 practice. Replace each `...` / TODO, then run:

    python practice/day1_exercises.py

Every exercise prints PASS or FAIL. Get them all to PASS.
"""

from decimal import Decimal

# --------------------------------------------------------------------------
# 1. Variables and f-strings
#    Build the message: "Job PAYROLL01 ended with ABEND S0C7"
# --------------------------------------------------------------------------
job = "PAYROLL01"
code = "S0C7"
message = ...  # TODO: use an f-string


# --------------------------------------------------------------------------
# 2. Lists (like OCCURS). Return the step names whose rc is >= 8.
# --------------------------------------------------------------------------
def failed_steps(steps: list[tuple[str, int]]) -> list[str]:
    # steps looks like [("SORTIN", 0), ("EXTRACT", 4), ("CALCPAY", 12)]
    ...  # TODO (bonus: do it in one line with a list comprehension)


# --------------------------------------------------------------------------
# 3. Dicts (like a lookup table). Return the description, or "UNKNOWN ABEND".
# --------------------------------------------------------------------------
ABEND_CODES = {
    "S0C7": "Data exception - non-numeric data in a packed/zoned decimal field",
    "S0C4": "Protection exception - invalid storage address",
    "SB37": "Out of space - dataset could not get more extents",
    "S806": "Load module not found in STEPLIB/JOBLIB/LINKLIST",
    "S322": "CPU time limit exceeded",
}


def describe(code: str) -> str:
    ...  # TODO: hint, look up dict.get()


# --------------------------------------------------------------------------
# 4. Money: why Decimal and not float?
#    Return the sum of the amounts as a Decimal, so 0.10 + 0.20 == 0.30 exactly.
# --------------------------------------------------------------------------
def total(amounts: list[str]) -> Decimal:
    ...  # TODO


# --------------------------------------------------------------------------
# 5. Exceptions (like abend handling). Convert text to int; on failure return -1.
# --------------------------------------------------------------------------
def safe_int(text: str) -> int:
    ...  # TODO: try / except ValueError


# --------------------------------------------------------------------------
# 6. Count abend codes across many jobs -> {"S0C7": 2, "SB37": 1}
# --------------------------------------------------------------------------
def count_abends(codes: list[str]) -> dict[str, int]:
    ...  # TODO (bonus: look up collections.Counter)


# ==========================================================================
# Checker - don't edit below
# ==========================================================================
def check(name, got, expected):
    print(f"{'PASS' if got == expected else 'FAIL'}  {name}" + ("" if got == expected else f"   got={got!r} expected={expected!r}"))


if __name__ == "__main__":
    check("1 f-string", message, "Job PAYROLL01 ended with ABEND S0C7")
    check("2 failed_steps", failed_steps([("SORTIN", 0), ("EXTRACT", 4), ("CALCPAY", 12), ("RPT", 8)]), ["CALCPAY", "RPT"])
    check("3 describe known", describe("SB37"), ABEND_CODES["SB37"])
    check("3 describe unknown", describe("S999"), "UNKNOWN ABEND")
    check("4 decimal total", total(["0.10", "0.20"]), Decimal("0.30"))
    check("5 safe_int ok", safe_int("42"), 42)
    check("5 safe_int bad", safe_int("4A"), -1)
    check("6 count_abends", count_abends(["S0C7", "SB37", "S0C7"]), {"S0C7": 2, "SB37": 1})
