---
declaration: theorem
origin: cited
lean: Cayley.pBlendOK_sound
statement: formalized
proof: formalized
---

# blend_leaf_sound

If a blended gap leaf passes on a box, then no admissible point of the box gives a Rupert pair $(s, s\, Q_j(r))$.

## Depends on

- [blend_leaf](def-blend-leaf.md)
- [blend_core](lem-blend-core.md)
- [Coefficient bound](../../lower-bounds-of-polynomials/the-coefficient-bound/thm-coef-bound.md)
- [Bernstein bound](../../lower-bounds-of-polynomials/the-bernstein-bound/thm-bern-bound.md)
- [packed_bounds](../../lower-bounds-of-polynomials/kronecker-packing/lem-packed-bounds.md)
- [Norm guard](../../lower-bounds-of-polynomials/kronecker-packing/lem-norm-guard.md)
- [Quick test](../gap-leaves/lem-quick-test.md)

## Proof

As for Theorem [gap_leaf_sound](../gap-leaves/thm-gap-leaf-sound.md), with Lemma [blend_core](lem-blend-core.md) in place of Theorem [Gap core](../the-blow-up/thm-gap-core.md). The rounded blend satisfies the same magnitude bound as a vertex, so Lemma [Norm guard](../../lower-bounds-of-polynomials/kronecker-packing/lem-norm-guard.md) applies.

## Lean

Formalized as [`Cayley.pBlendOK_sound`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.pBlendOK_sound).

## Sources

- [Noperthedron blueprint: chapters/certificates.tex, line 241](https://github.com/jcreedcmu/Noperthedron/blob/5c4867547a043fb9485a9fa718d13e3d350508d9/blueprint/src/chapters/certificates.tex#L241)
