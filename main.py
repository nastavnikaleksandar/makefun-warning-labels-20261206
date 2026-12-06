"""Deterministic, dependency-free Python 3 entry for make.fun competition.

Writes one original AI-voiced warning label to /output/entry.txt.

Optional environment variable:
  OUTPUT_DIR  Directory to write entry.txt into (default: /output).

Atomic write: a temporary file in the same directory is used with
os.replace so a crash cannot leave a partial entry.
No network, no APIs, no randomness, no model calls at runtime.
"""

import os
import tempfile


LABEL = (
    "Warning: Operating humans without a proper supervision protocol "
    "may result in unplanned vacations, mid-career crises, or both "
    "simultaneously during the same Tuesday."
)


def main():
    out_dir = os.getenv("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")

    # Atomic write: write to a temp file in the same directory, then replace.
    # This prevents a crash from leaving a partial/corrupt entry.txt.
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(LABEL)
        os.replace(tmp_path, target)
    except BaseException:
        # Clean up temp file on any crash; os.replace is best-effort too.
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()