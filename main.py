"""A 3am text from the fridge. Stdlib only."""

import os
from pathlib import Path

TEXT = (
    "hey. 3am, fourth visit. the cheese hasn't changed, and neither has "
    "what you're avoiding. take the water, close me gently. I'm cold, "
    "and I kind of miss you."
)
MAX_CHARS = 160


def validate(text: str = TEXT) -> None:
    if not text.strip():
        raise ValueError("entry text is empty")
    if "\n" in text:
        raise ValueError("entry must be one short line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")


def main() -> None:
    validate()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
