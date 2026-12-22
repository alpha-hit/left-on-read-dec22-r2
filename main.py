#!/usr/bin/env python3
"""Left on Read, One Sentence: Your Funniest Excuse. (Round 2 polish)

Constraint: one sentence, at most 120 characters. (The Round 1 entry
ran to 164 characters, so this round is deliberately much tighter.)

Candidate lines drafted fresh in this session:
1. "I read it at a red light, typed 'on my way' in my head, then spent
   days too embarrassed to admit I never left." (110 chars)
   Rejected: clean and relatable, but the 'on my way' lie is a familiar
   beat and the twist is the expected one.
2. "I opened it mid-sneeze, screenshotted it by accident, then panicked
   you'd think I was building evidence, not replying." (118 chars)
   Rejected: the evidence twist is fresh, but it needs a beat of
   explanation to land and the panic motive is thinner than shame.
3. "I read it holding a stranger's baby on the bus, rehearsed my
   reply so well I congratulated myself for sending it." (113 chars)
   Chosen: the most specific image (a stranger's baby explains both
   the read and the hands-full silence), a universal engine
   (rehearsing a reply until it feels done), and the self-congratulation
   twist lands in the final words. Revised after first write: the
   semicolon version (115 chars) was tightened to a single flowing
   clause, dropping the repeated subject so the punch arrives faster.

The program writes exactly that one sentence to entry.txt inside
MAKEFUN_OUTPUT_DIR (falling back to /output, then the current
directory), which is where the program/v1 harness reads it.
"""

import os
from pathlib import Path

ENTRY = (
    "I read it holding a stranger's baby on the bus, rehearsed my "
    "reply so well I congratulated myself for sending it."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    default = Path("/output")
    if default.is_dir() and os.access(default, os.W_OK):
        return default
    return Path.cwd()


def main() -> None:
    assert len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars, over 120"
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
