# Bonded Speech 2027: AI spam kills free accounts, a slashable stablecoin bond replaces them.
import os
from pathlib import Path

SENTENCE = "By December 2027, free social accounts die: the largest social platform will require a refundable $5 stablecoin bond to post, because AI spam made unbonded accounts worthless."


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
