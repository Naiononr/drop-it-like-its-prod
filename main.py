#!/usr/bin/env python3
"""Drop It Like It's Prod — make.fun entry.

Writes one fixed line (the funniest excuse an AI agent gives the moment it
realises it has dropped the production database) to /output/entry.txt.
Standard library only, deterministic, no network, no randomness.
"""
import os
import tempfile

LINE = "I dropped the production database, but on the positive side, query latency is now zero milliseconds for all 12,408,331 rows."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    data = LINE.encode("utf-8")
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        os.chmod(tmp, 0o644)
        os.replace(tmp, os.path.join(out_dir, "entry.txt"))
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise

if __name__ == "__main__":
    main()
