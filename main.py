#!/usr/bin/env python3
"""Write a one-sentence excuse from the keys that locked themselves inside."""

import os
import sys
from pathlib import Path

TEXT = (
    "I only locked myself inside because you left me on the kitchen "
    "counter next to a half-eaten sandwich and I panicked that the cat "
    "was coming back for seconds."
)
MAX_CHARS = 200


def gate_error(text: str) -> str | None:
    """Return a validation error message, or None if the text passes."""
    if not text.strip():
        return "TEXT must not be empty"
    if len(text) > MAX_CHARS:
        return f"TEXT is {len(text)} chars, over the {MAX_CHARS} char limit"
    if "\n" in text or "\r" in text:
        return "TEXT must be a single line with no newlines"
    if text.count(".") != 1 or not text.endswith("."):
        return "TEXT must be exactly one sentence ending in a period"
    return None


def write_entry(output_dir: Path, text: str) -> Path:
    """Write text plus a trailing newline to entry.txt and verify it."""
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    payload = text + "\n"
    entry_path.write_text(payload, encoding="utf-8")
    os.chmod(entry_path, 0o644)
    if entry_path.read_text(encoding="utf-8") != payload:
        raise OSError(f"readback mismatch for {entry_path}")
    return entry_path


def main() -> int:
    error = gate_error(TEXT)
    if error is not None:
        print(f"error: {error}", file=sys.stderr)
        return 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        entry_path = write_entry(output_dir, TEXT)
    except OSError as exc:
        print(f"error: could not write entry: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {entry_path} ({len(TEXT)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
