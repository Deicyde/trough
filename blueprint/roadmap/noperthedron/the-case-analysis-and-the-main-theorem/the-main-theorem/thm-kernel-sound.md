---
declaration: theorem
origin: cited
lean: Cayley.RootOK, Cayley.kernel_sound
statement: formalized
proof: formalized
---

# Soundness

If each of the 15 root boxes carries an accepted skeleton with accepted subtrees for its holes, then $\operatorname{\mathbf{P}}$ is not Rupert.

## Depends on

- [Reduction](../../the-reduction/the-reduced-domain/thm-reduction.md)
- [Coverage](../root-boxes/lem-cover.md)
- [root_covered](../the-tree-walk/lem-root-covered.md)

## Proof

If $\operatorname{\mathbf{P}}$ were Rupert, Theorem [Reduction](../../the-reduction/the-reduced-domain/thm-reduction.md) would give a reduced $(u, v, j, r)$ with a Rupert pair. By Lemma [Coverage](../root-boxes/lem-cover.md) it is a point of a root box, where it would be a bad point. Lemma [root_covered](../the-tree-walk/lem-root-covered.md) says there is none.

## Lean

Formalized as [`Cayley.RootOK`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.RootOK), [`Cayley.kernel_sound`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.kernel_sound).

## Sources

- [Noperthedron blueprint: chapters/main.tex, line 99](https://github.com/jcreedcmu/Noperthedron/blob/5c4867547a043fb9485a9fa718d13e3d350508d9/blueprint/src/chapters/main.tex#L99)
