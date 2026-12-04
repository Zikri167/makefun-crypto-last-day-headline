#!/usr/bin/env python3
"""Write the final headline for Crypto's Last Day to entry.txt."""

import os
import sys
from pathlib import Path

HEADLINE = "Coroner Rules Crypto a Suicide; Mourners Insist It Was Still Early"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 200


def validate_headline(text):
    """Check that the headline satisfies all output rules.

    Returns the UTF-8 encoded bytes when valid.
    Raises ValueError with a descriptive message otherwise.
    """
    if not isinstance(text, str):
        raise ValueError("headline must be a string")
    if len(text) < MIN_LENGTH or len(text) > MAX_LENGTH:
        raise ValueError(
            f"headline length {len(text)} is outside {MIN_LENGTH}-{MAX_LENGTH} characters"
        )
    if text.strip() == "":
        raise ValueError("headline must not be empty or whitespace only")
    if text != text.strip():
        raise ValueError("headline must not have leading or trailing whitespace")
    for index, ch in enumerate(text):
        code = ord(ch)
        is_c0_or_del = code < 0x20 or code == 0x7F
        is_c1 = 0x80 <= code <= 0x9F
        if is_c0_or_del or is_c1:
            raise ValueError(
                f"headline contains a control character U+{code:04X} at position {index}"
            )
    try:
        encoded = text.encode("utf-8", errors="strict")
    except UnicodeEncodeError as exc:
        raise ValueError(f"headline cannot be encoded as strict UTF-8: {exc}") from exc
    if encoded.decode("utf-8", errors="strict") != text:
        raise ValueError("headline failed the UTF-8 round-trip check")
    return encoded


def resolve_output_dir():
    """Return the directory that should receive entry.txt.

    An unset, empty, or whitespace-only MAKEFUN_OUTPUT_DIR falls back
    to the default location so a blank environment value cannot
    accidentally redirect the output to a relative directory.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured is not None and configured.strip() != "":
        return Path(configured)
    return Path(DEFAULT_OUTPUT_DIR)


def write_entry():
    """Validate the headline and write its exact bytes to entry.txt.

    After writing, the file is read back and compared byte-for-byte
    with the validated encoding; a mismatch is reported as an I/O
    failure instead of silently leaving a corrupt entry behind.
    """
    encoded = validate_headline(HEADLINE)
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / OUTPUT_FILENAME
    with open(target, "wb") as handle:
        handle.write(encoded)
        handle.flush()
        os.fsync(handle.fileno())
    written = target.read_bytes()
    if written != encoded:
        raise OSError(
            f"verification failed for {target}: wrote {len(encoded)} bytes "
            f"but read back {len(written)} bytes"
        )


def main():
    """Program entry point."""
    try:
        write_entry()
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
