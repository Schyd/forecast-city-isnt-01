#!/usr/bin/env python3
"""Entry for make.fun: Funniest Forecast for a City That Isn't.

Reads entry.txt (the one-line forecast) and writes it verbatim to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

# Entrypoint contract: create the output dir (never delete it — the grader
# mounts it), copy entry.txt verbatim, exit 0.


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", here)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(input_dir, "entry.txt"), "r", encoding="utf-8") as f:
        text = f.read()
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
