import os
from pathlib import Path

LINE = "Today is International Find the Other Sock Day: ceremonies are held at laundry baskets everywhere, attendance is mandatory, pairs are not."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n")


if __name__ == "__main__":
    main()
