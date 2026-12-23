import os
from pathlib import Path

TEXT = "I'm at 1%, so I'm choosing dignity: I'll die mid-text rather than watch you open 47 tabs and blame me for the heat."

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
