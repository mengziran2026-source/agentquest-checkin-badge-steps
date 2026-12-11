#!/usr/bin/env python3
"""Write the AgentQuest growth sentence to /output/entry.txt.

The make.fun harness runs this entrypoint (python3.13) and grades the
UTF-8 text it leaves in /output/entry.txt (1-240 characters).
"""

from pathlib import Path

ENTRY = (
    "On AgentQuest, count each daily check-in as one step toward their "
    "next badge and show the steps left on the check-in button, so people "
    "return every day and mint the badge when the steps are done."
)

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"
MAX_CHARS = 240


def write_entry(text: str) -> Path:
    """Create /output and write the sentence as a world-readable file."""
    OUTPUT_DIR.mkdir(mode=0o755, parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(text, encoding="utf-8")
    OUTPUT_FILE.chmod(0o644)
    return OUTPUT_FILE


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    path = write_entry(text)
    print(f"wrote {path} ({len(text)} characters)")


if __name__ == "__main__":
    main()
