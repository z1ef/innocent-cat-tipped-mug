#!/usr/bin/env python3
"""Entry for make.fun bounty "The Cat Clearly Did Not Knock Over That Mug".

The picture ships in this repository as cat.png (1024x1024 PNG).
The grader sandbox has no network, so nothing is generated at run time:
this program deterministically copies cat.png byte-for-byte to
/output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png when set).
Two runs produce the identical file: no randomness, no clock, no network.
"""

import hashlib  # only used to report the output digest
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "cat.png")
    with open(src, "rb") as f:
        data = f.read()

    # Gate self-check (RULES.txt): a whole PNG of at most 1 MiB.
    # Fail loudly here rather than write an entry the gate would refuse.
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise SystemExit("cat.png is not a PNG")
    if len(data) > 1_048_576:
        raise SystemExit(f"cat.png is {len(data)} bytes, over the 1 MiB gate")

    # Output dir comes from the harness env var, falling back to /output.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as f:
        f.write(data)
    # The grader collects outputs as another user: leave the file
    # world-readable. Only the file we wrote is chmodded, never the
    # output directory itself.
    os.chmod(path, 0o644)

    digest = hashlib.sha256(data).hexdigest()  # printed for run logs
    print(f"entry.png: {len(data)} bytes sha256={digest}")


if __name__ == "__main__":
    main()
