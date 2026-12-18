import os
from pathlib import Path

ENTRY = "Fourth opening, 2 a.m., family group chat: Dad said \"just water\" so I told Grandma he's awake — she's already frying his eggs."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
