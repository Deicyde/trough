---
declaration: theorem
origin: cited
lean: Cayley.Projective.innerPt_mem, Cayley.Projective.support_sound, Cayley.Projective.gap_of_support
statement: formalized
proof: formalized
---

# gap_leaf_sound

A passing witness leaf covers its box.

## Depends on

- [bad](../boxes/def-bad.md)
- [View signs](lem-view-signs.md)
- [Support comparison](lem-ordinary.md)
- [Paired contact](lem-paired.md)
- [Tabulated scores](lem-scores.md)

## Proof

Convexity gives $S\in\operatorname{\mathbf{P}}$. For each normal use the ordinary comparison or the paired comparison against the true maximizing vertex. In both cases $w\cdot QS$ dominates every outer score and is positive since $q-E>0$. The view signs complete the witness.

## Lean

Formalized as [`Cayley.Projective.innerPt_mem`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.innerPt_mem), [`Cayley.Projective.support_sound`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.support_sound), [`Cayley.Projective.gap_of_support`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.gap_of_support).

## Sources

- [Noperthedron blueprint: chapters/certificates.tex, line 173](https://github.com/jcreedcmu/Noperthedron/blob/8de0a8066cfb07024a955184c1558d2c3eb0e1db/blueprint/src/chapters/certificates.tex#L173)
