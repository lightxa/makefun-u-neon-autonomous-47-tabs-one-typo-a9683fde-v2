"""Incident report writer.

One typo, forty seven tabs, and a grievance procedure.
Writes the single report line to /output/entry.txt.
"""

import os

_PART_A = "My incident report for opening 47 tabs "
_PART_B = "to fix one typo: the typo got a union rep "
_PART_C = "by tab 12, tenure by tab 30, and by tab 47 "
_PART_D = "it had filed a complaint against me."

REPORT_LINE = _PART_A + _PART_B + _PART_C + _PART_D

OUT_PATH = "/output/entry.txt"


def _check_report(line):
    """Keep the sealed gate happy: one real line, 1 to 200 chars."""
    if not line or line.strip() == "":
        raise ValueError("report line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("report line must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("report line must be 1-200 characters")


def main():
    _check_report(REPORT_LINE)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(REPORT_LINE + "\n")


if __name__ == "__main__":
    main()
