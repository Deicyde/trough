"""Scratch site only: run MkDocs with diagnostics, optionally with fast_lists.py installed (Markdown 3.10.3).

Every thread's Python stack goes to STACKS every SECONDS seconds and on a fatal signal; PAGES gets a line every 5,000
pages of each phase, and current-page.txt beside it names the page being read or built.

usage: python mkdocs_run.py STACKS SECONDS PAGES patch|plain MKDOCS-ARGUMENTS...
"""
import faulthandler
import resource
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
stacks_path, seconds, pages_path, mode = sys.argv[1], int(sys.argv[2]), Path(sys.argv[3]), sys.argv[4]
stacks = open(stacks_path, "w")
faulthandler.enable(file=stacks, all_threads=True)
faulthandler.dump_traceback_later(seconds, repeat=True, file=stacks)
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
sys.argv = ["mkdocs", *sys.argv[5:]]
from mkdocs.__main__ import cli  # noqa: E402

cli()
