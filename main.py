import os
from pathlib import Path

LINE = "Ho ho—sorry, the list said 'bike,' the elves read 'like,' and now your kid has 400 followers."

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
