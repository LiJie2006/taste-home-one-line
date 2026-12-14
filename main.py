"""Taste of home: one line, one trick.

Prints the line and writes entry.txt into MAKEFUN_OUTPUT_DIR
(default /output). No clock, no randomness, no network —
the same bytes on every run.
"""

import os

TRICK = (
    "A pinch of sugar in tomato eggs and suddenly it's not "
    "dinner, it's Mom yelling that the rice is ready from two "
    "rooms away."
)


def serve() -> None:
    # Same serving to the output file and to stdout.
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    target = os.path.join(destination, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as stream:
        stream.write(TRICK)
    print(TRICK)


if __name__ == "__main__":
    serve()
