"""Scratch site only: run MkDocs, dumping every thread's Python stack into STACKS every SECONDS seconds.

usage: python mkdocs_traced.py STACKS SECONDS MKDOCS-ARGUMENTS...
"""
import faulthandler
import sys

stacks = open(sys.argv[1], "w")
faulthandler.dump_traceback_later(int(sys.argv[2]), repeat=True, file=stacks)
sys.argv = ["mkdocs", *sys.argv[3:]]
from mkdocs.__main__ import cli  # noqa: E402

cli()
