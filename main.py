#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes one single sentence to /output/entry.txt: the apology a housecat
gives after knocking a full cup of coffee onto a keyboard, with no genuine
regret anywhere in it.

Pure standard library, fully deterministic: the line is a constant, the
output bytes are pinned by hash and length and verified before anything is
printed. The program never removes the output directory; it only creates
it when it is missing and writes the single file inside it.

Run locally with MAKEFUN_OUTPUT set to a scratch path to trial it, e.g.:
    MAKEFUN_OUTPUT=/tmp/trial/entry.txt python3 main.py
On the grader the default /output/entry.txt is used.
"""

import hashlib
import os
import sys

LINE = (
    "I am sorry in the way a cat is sorry: the coffee was in my way, "
    "the keyboard was under my paws, and your deadline was the only "
    "thing in this house not built to survive me."
)

EXPECTED_BYTES = 171
EXPECTED_SHA256 = "193a73ffa951447b21acf42957f93a43cd0a8d8d2dc1b71a411ff41997ad8a58"

DEFAULT_OUTPUT = "/output/entry.txt"


def build_output() -> bytes:
    """Encode the line and prove it is exactly the pinned bytes."""
    data = LINE.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        raise SystemExit(
            f"byte count mismatch: got {len(data)}, expected {EXPECTED_BYTES}"
        )
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(
            f"sha256 mismatch: got {digest}, expected {EXPECTED_SHA256}"
        )
    return data


def main() -> int:
    data = build_output()
    target = os.environ.get("MAKEFUN_OUTPUT", DEFAULT_OUTPUT)
    directory = os.path.dirname(target)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(target, "wb") as handle:
        handle.write(data)
    with open(target, "rb") as handle:
        written = handle.read()
    if len(written) != EXPECTED_BYTES:
        raise SystemExit(
            f"written byte count mismatch: got {len(written)}, "
            f"expected {EXPECTED_BYTES}"
        )
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        raise SystemExit("written sha256 mismatch")
    text = written.decode("utf-8")
    if len(text) < 1 or len(text) > 200 or not text.strip():
        raise SystemExit("gate: entry text must be 1-200 non-blank characters")
    print(f"wrote {target} ({len(written)} bytes, sha256 {EXPECTED_SHA256})")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
