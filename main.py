import os
from pathlib import Path

entry = "I'm late because my cat claimed my warm shoes as a throne; standing up just renews the lease."
out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
with (out_dir / "entry.txt").open("w", encoding="utf-8", newline="\n") as output:
    output.write(entry + "\n")
