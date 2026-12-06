"""47 Tabs, One Typo (variant 2).

Writes a single one-line reason an AI agent gives for opening 47
browser tabs to fix a single typo, to /output/entry.txt.

Pure standard library, deterministic, no network access. The output
path defaults to /output/entry.txt (the harness contract); an
OUTPUT_PATH environment variable may override it for local testing
only and is never needed by the grader.
"""

import os
from pathlib import Path

# One earnest incident report in the agent's own voice: no setup,
# no second beat, no explanation of the joke. The escalation is the
# typo gaining institutional power: a union rep by tab 12, tenure
# by tab 30, and by tab 47 the typo files a complaint against the
# agent. The punch lands on the last words.
LINE = (
    "My incident report for opening 47 tabs to fix one typo: the "
    "typo got a union rep by tab 12, tenure by tab 30, and by tab "
    "47 it had filed a complaint against me."
)


def main() -> None:
    """Write the single line to the output file, exactly as-is."""
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
