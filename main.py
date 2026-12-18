import os
from pathlib import Path

CONFESSION = "I don't die at the climax, I resign — after 3 years of you rewinding the kiss 40 times, then blaming me for buffering."

def main():
    assert 1 <= len(CONFESSION) <= 280, len(CONFESSION)
    target_dir = Path(os.getenv("MAKEFUN_OUTPUT_DIR") or "/output")
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(CONFESSION + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
