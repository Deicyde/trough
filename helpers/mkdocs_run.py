"""Scratch site only: run MkDocs, with fast_lists.py installed when asked (Markdown 3.10.3).

A fatal signal dumps every thread's Python stack into STACKS (faulthandler.enable). There are no timed dumps: those
read the running thread's frames without the GIL, and runs 3 and 4 lost MkDocs in the middle of one each time. PAGES
gets a line every 5,000 pages of each phase, and current-page.txt beside it names the page being read or built.

usage: python mkdocs_run.py STACKS PAGES patch|plain MKDOCS-ARGUMENTS...
"""
import faulthandler
import resource
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
stacks_path, pages_path, mode = sys.argv[1], Path(sys.argv[2]), sys.argv[3]
stacks = open(stacks_path, "w")
faulthandler.enable(file=stacks, all_threads=True)
if mode == "patch":
    import fast_lists

    fast_lists.install()
import markdown  # noqa: E402
import mkdocs.commands.build as build  # noqa: E402

pages = open(pages_path, "a", buffering=1)
current = pages_path.with_name("current-page.txt")
pages.write(f"markdown {markdown.__version__} ({mode}), recursion limit {sys.getrecursionlimit()}, "
            f"stack limit {resource.getrlimit(resource.RLIMIT_STACK)}\n")
start = time.time()
count = {"read": 0, "built": 0}


def tracked(phase, real):
    def run(page, *args, **kwargs):
        count[phase] += 1
        current.write_text(f"{phase} {count[phase]} {page.file.src_uri}\n")
        if count[phase] % 5000 == 0:
            rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024
            pages.write(f"{time.time() - start:6.0f}s {phase} {count[phase]} maxrss={rss}MB {page.file.src_uri}\n")
        return real(page, *args, **kwargs)

    return run


build._populate_page = tracked("read", build._populate_page)
build._build_page = tracked("built", build._build_page)
sys.argv = ["mkdocs", *sys.argv[4:]]
from mkdocs.__main__ import cli  # noqa: E402

cli()
