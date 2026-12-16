---
declaration: theorem
origin: cited
lean: Cayley.kernel_sound
statement: formalized
proof: formalized
---

# Soundness

If each of the 12 root boxes is certified, then $\operatorname{\mathbf{P}}$ is not Rupert.

## Depends on

- [Reduction](../../the-reduction/the-reduced-domain/thm-reduction.md)
- [Coverage](../root-boxes/lem-cover.md)
- [walk](../the-tree-walk/thm-walk.md)
- [two_normals](../../boxes-and-leaf-certificates/two-separating-normals/thm-two-normals.md)
- [certified](../checking-small-subtrees/def-certified.md)

## Proof

If $\operatorname{\mathbf{P}}$ were Rupert, Theorem [Reduction](../../the-reduction/the-reduced-domain/thm-reduction.md) would give a reduced $(u, v, j, r)$ with a Rupert pair. By Lemma [Coverage](../root-boxes/lem-cover.md) it is a point of a root box, where Theorem [walk](../the-tree-walk/thm-walk.md) supplies two separating normals. This contradicts Theorem [two_normals](../../boxes-and-leaf-certificates/two-separating-normals/thm-two-normals.md).

## Lean

Formalized as [`Cayley.kernel_sound`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.kernel_sound).

## Sources

- [Noperthedron blueprint: chapters/main.tex, line 116](https://github.com/jcreedcmu/Noperthedron/blob/2a9baf700dd7f84176d40400c431b7ff6ba09545/blueprint/src/chapters/main.tex#L116)
