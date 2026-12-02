---
declaration: lemma
origin: cited
lean: Cayley.root_covered, Cayley.Checker.holes
statement: formalized
proof: formalized
---

# root_covered

If the skeleton is accepted on a root box when holes count as passing, its holes are exactly the boxes of the listed subtrees, and every listed subtree is accepted on its box, then the root box is covered.

## Depends on

- [walk](thm-walk.md)

## Proof

A bad point of the root box lies in a hole, by the same induction as Theorem [walk](thm-walk.md), and the hole's box is covered.

## Lean

Formalized as [`Cayley.root_covered`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.root_covered), [`Cayley.Checker.holes`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Checker.holes).

## Sources

- [Noperthedron blueprint: chapters/main.tex, line 82](https://github.com/jcreedcmu/Noperthedron/blob/5c4867547a043fb9485a9fa718d13e3d350508d9/blueprint/src/chapters/main.tex#L82)
