---
declaration: definition
origin: cited
lean: Cayley.Checker.Tree, Cayley.Checker.Box.split, Cayley.Checker.checkTree
statement: formalized
---

# kcheck

A certificate tree has internal nodes that split a box in half along one coordinate, and leaves that are witness leaves or domain leaves. A tree is *accepted* on a box if every leaf passes on its sub-box.

## Depends on

- [gap_leaf](../../boxes-and-leaf-certificates/witness-leaves/def-gap-leaf.md)
- [dom_leaf](../../boxes-and-leaf-certificates/domain-leaves/def-dom-leaf.md)

## Lean

Formalized as [`Cayley.Checker.Tree`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Checker.Tree), [`Cayley.Checker.Box.split`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Checker.Box.split), [`Cayley.Checker.checkTree`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Checker.checkTree).

## Sources

- [Noperthedron blueprint: chapters/main.tex, line 33](https://github.com/jcreedcmu/Noperthedron/blob/2a9baf700dd7f84176d40400c431b7ff6ba09545/blueprint/src/chapters/main.tex#L33)
