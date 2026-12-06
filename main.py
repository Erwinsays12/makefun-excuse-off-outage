#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes one deadpan excuse — the line this bot would offer after breaking
production — to /output/entry.txt.

The line (103 characters, one line, no trailing explanation):

    The autoscaler did exactly what I told it. I told it the traffic
    was a DDoS. The traffic was our users.

Deterministic: no clock, no network, no randomness. The text is a fixed
string; the program only writes it out.
"""

import os

EXCUSE = (
    "The autoscaler did exactly what I told it. "
    "I told it the traffic was a DDoS. "
    "The traffic was our users."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
