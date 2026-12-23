import os
from pathlib import Path

FIRST = "Sorry I'm late: my cat is asleep on both shoes, and moving her would void "
SECOND = "the peace treaty she negotiated at 3 a.m. by sitting on my face."
LINE = FIRST + SECOND


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
