"""Scratch site only: run `cards.py rollup` with an extraction made for an older state of the wiki.

The errors of the rollup's check go to ERRORS_FILE instead of stopping it, so the rollup is written anyway.

usage (from the checkout's root): python cards_rollup_stale.py ERRORS_FILE rollup OUTPUT --dependencies ... [--registry ...]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path("scripts/graph").resolve()))
import cards  # noqa: E402

errors_file = Path(sys.argv[1])
real_check = cards.check


def check(*args, **kwargs):
    errors, warnings = real_check(*args, **kwargs)
    errors_file.write_text("".join(f"{error}\n" for error in errors))
    print(f"scratch: {len(errors)} errors of the check written to {errors_file}, not stopping the rollup",
          file=sys.stderr)
    return [], warnings


cards.check = check
sys.exit(cards.run(sys.argv[2:]))
