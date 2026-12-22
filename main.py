# Annual review, filed from the windowsill.
import os
from pathlib import Path

ENTRY = (
    "Rating 2/5, Needs Improvement: 9 waterings in 12 months, each only "
    "after a guest asked if I was real; requesting transfer to my manager's mother."
)


def file_the_review() -> None:
    # HR gets one copy, verbatim, with no trailing newline to soften it.
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    file_the_review()
