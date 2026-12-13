"""Write the one-line Bitcoin call for Friday, Dec 18, 2026."""
import os
from pathlib import Path

LINE = (
    "Friday, Dec 18: BTC $49,850. Dec 11's $45,649 low held above "
    "Dec 5's $40,833, so closing above $48,288 forces shorts to cover "
    "toward $51,100."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
