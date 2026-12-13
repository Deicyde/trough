"""Scratch site only: run `sync_wiki.py lean-facts` with an extraction made for an older state of the wiki.

The checks that refuse such an extraction are off: credited declarations it has no row for, articles it found
uncompiled, and a registry that does not speak for this checkout's credit or for that extraction. Every other check
stays. A page whose declarations the extraction lacks builds with what its annotations record.

usage (from the checkout's root): python lean_facts_stale.py DEPENDENCIES [REGISTRY]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path("scripts/graph").resolve()))
import sync_wiki  # noqa: E402


def nothing(*args, **kwargs):
    return []


for name in ("uncovered_owners", "uncompiled_articles", "registry_problems", "extraction_problems"):
    assert callable(getattr(sync_wiki, name)), name
    setattr(sync_wiki, name, nothing)
registry = Path(sys.argv[2]) if len(sys.argv) > 2 else None
sys.exit(sync_wiki.run_lean_facts(Path(sys.argv[1]), registry))
