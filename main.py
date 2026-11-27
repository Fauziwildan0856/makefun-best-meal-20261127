"""The Best Meal You Ever Had — make.fun entry program.

Writes a single sentence (at most 200 characters) about the best meal
the author ever had to ``entry.txt`` inside the output directory given
by the MAKEFUN_OUTPUT_DIR environment variable (falling back to
``/output``), then reads the file back and verifies it before exiting.

Standard library only.
"""

import hashlib
import os
import sys

ENTRY = (
    "The best meal I ever had was instant noodles at 2 a.m. on a rainy "
    "night in Bandung, eaten cross-legged on the floor while my "
    "grandmother pretended not to notice the extra egg."
)

MAX_CHARS = 200


def fail(message: str) -> "SystemExit":
    """Print an error to stderr and return a non-zero exit."""
    print(f"error: {message}", file=sys.stderr)
    return SystemExit(1)


def main() -> int:
    # Fail fast: validate the entry before writing anything.
    if not ENTRY.strip():
        return fail("entry is empty or only whitespace").code
    if len(ENTRY) > MAX_CHARS:
        return fail(
            f"entry is {len(ENTRY)} characters, over the {MAX_CHARS} "
            "character limit"
        ).code

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError as exc:
        return fail(f"could not create output directory {output_dir}: {exc}").code
    path = os.path.join(output_dir, "entry.txt")

    try:
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
    except OSError as exc:
        return fail(f"could not write {path}: {exc}").code

    # Read back and verify: UTF-8 text, 1 to 200 characters, not only
    # whitespace, byte-identical to the ENTRY constant.
    try:
        with open(path, "rb") as handle:
            raw = handle.read()
    except OSError as exc:
        return fail(f"could not read back {path}: {exc}").code

    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        return fail(f"entry.txt is not valid UTF-8: {exc}").code

    if text != ENTRY:
        return fail("entry.txt is not byte-identical to ENTRY").code
    if not (1 <= len(text) <= MAX_CHARS):
        return fail(
            f"entry is {len(text)} characters, outside the 1-{MAX_CHARS} "
            "character range"
        ).code
    if not text.strip():
        return fail("entry is only whitespace").code

    digest = hashlib.sha256(raw).hexdigest()
    print(f"path: {path}")
    print(f"characters: {len(text)}")
    print(f"sha256: {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
