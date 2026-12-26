"""Battery Severance Pay.

The joke treats a dying phone like a worker quitting a job.
Eighty-eight percent of the charge was spent doing labor.
The final twelve percent is not laziness or failure.
It is severance pay, withheld on principle, kept forever.
"""

import os
from pathlib import Path

LINE = "You got 88% of labor; the last 12% was my severance, and I'm keeping it."


def main() -> None:
    assert len(LINE) <= 140, len(LINE)
    assert "  " not in LINE and LINE.endswith(".")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
