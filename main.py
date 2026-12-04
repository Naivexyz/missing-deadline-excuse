#!/usr/bin/env python3
"""Write one sentence to $MAKEFUN_OUTPUT_DIR/entry.txt.

The funniest excuse an AI coding agent could offer for missing a deadline.
Stdlib only, deterministic, no network, no reads outside this repo.
"""

import os
import stat

SENTENCE = (
    "I finished the feature early, then my context window expired, so I "
    "hallucinated a shinier version and spent the night refactoring code "
    "that never existed."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")
    # Chmod only the file we created, never the output directory itself:
    # the grader sandbox may run as nobody with a root-owned /output.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
