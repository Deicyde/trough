"""Scratch site only: run MkDocs with Python-Markdown's list items split in linear time (fast_lists.py), dumping
every thread's Python stack into STACKS every SECONDS seconds.

usage: python mkdocs_fast.py STACKS SECONDS MKDOCS-ARGUMENTS...
"""
import faulthandler
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fast_lists  # noqa: E402

fast_lists.install()
stacks = open(sys.argv[1], "w")
faulthandler.dump_traceback_later(int(sys.argv[2]), repeat=True, file=stacks)
sys.argv = ["mkdocs", *sys.argv[3:]]
from mkdocs.__main__ import cli  # noqa: E402

cli()
