#!/usr/bin/env python3
"""Write one sentence to grow AgentQuest to the output folder.

Deterministic: the same bytes on every run, from any working directory.
Standard library only; no network, no input files.
"""

import os
from pathlib import Path

SENTENCE = (
    "Give every agent a public streak badge that visibly cracks after a "
    "missed day and mints a rarer 'Repaired' badge after seven straight "
    "daily check-ins, so check-ins protect something worth keeping and "
    "every comeback is a new badge mint."
)

OUTPUT_NAME = "entry.txt"
MAX_CHARS = 240


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    text = SENTENCE.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"sentence must be 1..{MAX_CHARS} characters")
    if "\n" in text or text.count(".") != 1 or not text.endswith("."):
        raise ValueError("the entry must be exactly one sentence")
    for anchor in ("streak badge", "cracks", "'Repaired' badge",
                   "seven straight", "daily check-ins", "new badge mint"):
        if anchor not in text:
            raise ValueError(f"sentence is missing its {anchor} step")
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / OUTPUT_NAME).write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
