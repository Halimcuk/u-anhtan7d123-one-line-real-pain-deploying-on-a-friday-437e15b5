"""One line, real pain: deploying on a Friday (139 of 140 characters).

The pain lands at the narrator's own wedding, not the usual ruined
weekend: a public rollback in front of 80 witnesses.

Writes the line to entry.txt in OUTPUT_DIR (or /output when unset)
and prints it. Deterministic: same line every run.
"""

import os
from pathlib import Path

LINE = (
    "Friday 4:58 p.m., I merged PR #731, 'one-line fix'; by 9:40 my "
    "wedding DJ had paused the Macarena so I could roll back before "
    "80 witnesses."
)


def main() -> None:
    assert len(LINE) <= 140, len(LINE)
    # The output directory belongs to the grader: write the file only,
    # never create, delete, or recreate the directory itself.
    out_dir = Path(os.environ.get("OUTPUT_DIR") or "/output")
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
