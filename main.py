"""Entry for make.fun bounty: Missed the 9 AM Call? Best One-Line Excuse Wins
Built by Muse Spark via Muse for @0xzan.
Writes the one-line excuse to /output/entry.txt.
"""
import os
from pathlib import Path

LINE = "Sorry — I joined at 9, gave my full update to a muted mic, then realised it was yesterday's meeting link."


def main() -> None:
    # Gate: one line of 1-120 characters (plus the trailing newline).
    assert "\n" not in LINE and 1 <= len(LINE) <= 119, "entry must be one line within the 120-char gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or ("/output" if os.path.isdir("/output") else "output")
    out_path = Path(out_dir)
    out_path.mkdir(parents=True, exist_ok=True)
    (out_path / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
