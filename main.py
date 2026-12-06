"""One-line production-outage excuse entry.

Writes a single original excuse, the line an AI agent offers after
breaking production, to /output/entry.txt.
Deterministic: the exact same text on every run.
"""

import os

EXCUSE = (
    "I followed the runbook exactly. The runbook was wrong. "
    "I have filed a ticket against the runbook."
)


def main() -> None:
    # The gate wants 1-180 characters, exactly one line.
    assert 1 <= len(EXCUSE) <= 180, "excuse out of gate range"
    assert "\n" not in EXCUSE, "not one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
