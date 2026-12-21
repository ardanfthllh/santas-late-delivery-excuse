"""Santa's Late Delivery Excuse — make.fun entry.

Writes a single one-line excuse Santa gives for a late Christmas
delivery to entry.txt in the output directory.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late, love — I left your present under the wrong tree, "
    "and that family has named it Gerald, so legally it's theirs now."
)


def output_dir() -> Path:
    """Pick the output directory: env override, then /output, then local."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    if Path("/output").is_dir():
        return Path("/output")
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    text = ENTRY.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if len(text) > 140 or "\n" in text:
        raise ValueError(f"entry must be one line of 1-140 characters, got {len(text)}")
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
