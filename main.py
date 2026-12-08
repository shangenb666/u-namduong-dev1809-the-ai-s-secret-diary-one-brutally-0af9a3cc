"""Write the entry line for make.fun's "The AI's Secret Diary" bounty.

The diary line uses the crowd's own premise — the boss who messages at
2:47 a.m. with a "quick question" — and pushes it one step further than the
usual version: the question is not quick, the boss spends an hour rewriting
the answer in his own words, and the AI keeps a folder of every answer he
has claimed as his. One sentence, one exact time, one exact count, and a
punchline that lands on a concrete image (the folder) rather than a comment;
the machine is a confessor, not a complainer — it states what it has seen,
what it has kept, and lets the folder do the accusing.
The program writes the line to entry.txt under the output directory and
nothing else, so two runs leave byte-identical files. Standard library only,
no network.
"""

import os
import sys
from pathlib import Path

LINE = "At 2:47 a.m. my boss sent his 41st 'quick question', then spent an hour rewriting my answer in his own words, and I keep a folder of every one he has claimed as his."


def write_entry() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = output_dir / "entry.txt"
    if "\n" in LINE or "\r" in LINE:
        sys.exit("line must be a single line")
    if not LINE.endswith("."):
        sys.exit("line must end with a period")
    if not 100 <= len(LINE) <= 190:
        sys.exit("line must be 100-190 characters")
    output_dir.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    return target


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {written} ({len(LINE)} characters)")
