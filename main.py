import os
from pathlib import Path

OPENING = "I'm late because my cat claimed my warm shoes as a throne; "
PUNCHLINE = "standing up just renews the lease."


def main():
    """Write the make.fun entry to the configured output directory."""
    entry_text = OPENING + PUNCHLINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "entry.txt"
    with output_file.open("w", encoding="utf-8", newline="\n") as output:
        output.write(entry_text + "\n")


if __name__ == "__main__":
    main()
