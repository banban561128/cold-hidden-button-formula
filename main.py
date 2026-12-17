#!/usr/bin/env python3
"""Write the cold-email subject line formula entry to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Formula: [Company]'s [page] hides [key action] — [number]-minute fix inside. "
    "Example: Loop's pricing page hides its demo button — 4-minute fix inside."
)


def main() -> None:
    words = ENTRY.split()
    if len(words) >= 40:
        raise ValueError(f"Entry must be under 40 words, got {len(words)}")

    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")

    # Read back and verify the file matches the entry exactly, so a
    # truncated or corrupted write fails loudly instead of silently.
    written = output_path.read_text(encoding="utf-8")
    if written != ENTRY + "\n":
        raise RuntimeError(
            f"Verification failed for {output_path}: "
            f"expected {ENTRY + chr(10)!r}, got {written!r}"
        )

    print(ENTRY)


if __name__ == "__main__":
    main()
