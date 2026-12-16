---
declaration: lemma
origin: cited
lean: Cayley.Checker.certified_split
statement: formalized
proof: formalized
---

# certified_split

If both halves of a split are certified then the parent box is certified.

## Depends on

- [certified](def-certified.md)

## Proof

Choose an accepted tree for each half. Join them under a single split along the chosen coordinate. The checker accepts the resulting tree because it accepts both subtrees.

## Lean

Formalized as [`Cayley.Checker.certified_split`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Checker.certified_split).

## Sources

- [Noperthedron blueprint: chapters/main.tex, line 84](https://github.com/jcreedcmu/Noperthedron/blob/2a9baf700dd7f84176d40400c431b7ff6ba09545/blueprint/src/chapters/main.tex#L84)
