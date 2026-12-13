"""Python-Markdown 3.10.3's OListProcessor.get_items in linear time (scratch site only).

The original appends each line to the item it continues with str.format, copying the whole item every time, so an
item holding a long nested list (a nav file's) costs the square of its size. This keeps each item's lines in a list
and joins them once: the same items, in the same order.
"""
import re

import markdown
import markdown.blockprocessors as blockprocessors

assert markdown.__version__ == "3.10.3", markdown.__version__
assert blockprocessors.UListProcessor.get_items is blockprocessors.OListProcessor.get_items
original_get_items = blockprocessors.OListProcessor.get_items


def get_items(self, block: str) -> list[str]:
    items: list[list[str]] = []
    for line in block.split("\n"):
        m = self.CHILD_RE.match(line)
        if m:
            if not items and self.TAG == "ol":
                INTEGER_RE = re.compile(r"(\d+)")
                self.STARTSWITH = INTEGER_RE.match(m.group(1)).group()
            items.append([m.group(3)])
        elif self.INDENT_RE.match(line):
            if items[-1][0].startswith(" " * self.tab_length):
                items[-1].append(line)
            else:
                items.append([line])
        else:
            items[-1].append(line)
    return ["\n".join(lines) for lines in items]


def install() -> None:
    blockprocessors.OListProcessor.get_items = get_items
