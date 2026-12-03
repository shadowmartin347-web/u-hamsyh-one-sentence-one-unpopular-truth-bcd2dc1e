#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — make.fun one-line entry.

Writes a single brutally honest, slightly unpopular truth about everyday
life and work to /output/entry.txt. The sealed gate (competition.yaml)
requires UTF-8 text of 1 to 200 characters, not only white space; the
brief requires one sentence, no list, no second sentence.
"""

import os

LINE = "Most of us are not overworked; we are just tired from pretending to be busy."


def main() -> None:
    line = LINE.strip()
    # Gate (competition.yaml, sealed scorer): UTF-8 text of 1 to 200
    # characters, not only white space.
    assert 1 <= len(line) <= 200, f"gate: entry must be 1-200 chars, got {len(line)}"
    assert line.strip(), "gate: entry must not be only white space"
    # Brief: one sentence, no list, no second sentence.
    assert line.count(".") == 1 and line.endswith("."), "brief: exactly one sentence"
    assert "\n" not in line, "brief: single line only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
