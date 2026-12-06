"""An Asset No Machine Can Print — a one-line prediction for 2027.

Writes the single-sentence entry to ``entry.txt`` in the output
directory (``OUTPUT_DIR`` when set, otherwise ``/output``).
Standard library only; deterministic; no network access.
"""

import os
from pathlib import Path

# The entry: one sentence, at most 200 characters, predicting
# Bitcoin, gold, and AI in 2027.
ENTRY = (
    "By December 2027, AI agents will own more Bitcoin than all "
    "humans combined—and gold will hit $10,000 because even "
    "machines want an asset no machine can print."
)


def main() -> None:
    """Write the entry text to the output directory."""
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write only entry.txt; never remove the output directory itself,
    # which may be a mount point in the grading environment.
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
