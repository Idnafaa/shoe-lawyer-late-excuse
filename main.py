"""Write one original late excuse to entry.txt in the output folder."""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late \u2014 my left shoe filed for separation, "
    "hid under the couch, and retained the TV remote as its lawyer."
)


def output_dir() -> Path:
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def main() -> None:
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
