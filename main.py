#!/usr/bin/env python3
"""Write one newspaper headline from crypto's last day to /output/entry.txt.

Stdlib only, no network, no files read outside this repository.
Deterministic: the same bytes on every run.
"""

import os

HEADLINE = "SATOSHI, STILL MISSING, DECLARED CRYPTO'S SOLE HEIR; INHERITS 1.1 MILLION COINS WORTH $0"


def main():
    out_dir = "/output"
    created = False
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)
        created = True
        # Only chmod the directory in the branch where this program
        # itself just created it. Never chmod a pre-existing /output.
        os.chmod(out_dir, 0o755)

    data = (HEADLINE + "\n").encode("utf-8")
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    target_path = os.path.join(out_dir, "entry.txt")

    with open(tmp_path, "wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, target_path)
    os.chmod(target_path, 0o644)


if __name__ == "__main__":
    main()
