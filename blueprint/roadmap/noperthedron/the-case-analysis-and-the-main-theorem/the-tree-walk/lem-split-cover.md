---
declaration: lemma
origin: cited
lean: Cayley.split_cover, Cayley.split_inv
statement: formalized
proof: formalized
---

# split_cover

Every point of a box is a point of one of its two halves.

## Depends on

- [kcheck](def-kcheck.md)

## Proof

If $2^K X_d \le c_d$ the point lies in the lower half, otherwise in the upper half; the other coordinates are unchanged (or all doubled, when the scale is increased).

## Lean

Formalized as [`Cayley.split_cover`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.split_cover), [`Cayley.split_inv`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.split_inv).

## Sources

- [Noperthedron blueprint: chapters/main.tex, line 51](https://github.com/jcreedcmu/Noperthedron/blob/5c4867547a043fb9485a9fa718d13e3d350508d9/blueprint/src/chapters/main.tex#L51)
