import os
from pathlib import Path

LINE = "Today is National Second Cup of Tea Day: the first one was just a rehearsal."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n")


if __name__ == "__main__":
    main()
