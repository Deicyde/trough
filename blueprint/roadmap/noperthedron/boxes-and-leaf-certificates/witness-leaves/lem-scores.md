---
declaration: lemma
origin: cited
lean: Cayley.Checker.supports, Cayley.quick_bit, Cayley.Projective.scores, Cayley.blendS_err, Cayley.Projective.point_err
statement: formalized
proof: formalized
---

# Tabulated scores

Let $\varepsilon=2^{-60}$ and $E=\varepsilon\|w\|_1$. With the tabulated coordinates rescaled to real units, the named top score $q$ exceeds $E$. Every true outer score is at most $q+E$. At paired contact the named vertex itself maximizes the true score. The coordinate error of the tabulated inner point $\hat S$ is at most $\varepsilon$.

## Depends on

- [gap_leaf](def-gap-leaf.md)
- [vertex_approx](../../irrational-data/lem-vertex-approx.md)

## Proof

One packed comparison uses 90 slots of 320 bits to compare $q$ with all tabulated scores. The checker bounds the digits to prevent carries. At contact it requires a margin of $2E$ over every other vertex. Each score changes by at most $E$ under the coordinate errors. The vertex numerators are multiples of eight, so the blend is exact on the stored grid. Its error is a convex combination of endpoint errors.

## Lean

Formalized as [`Cayley.Checker.supports`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Checker.supports), [`Cayley.quick_bit`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.quick_bit), [`Cayley.Projective.scores`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.scores), [`Cayley.blendS_err`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.blendS_err), [`Cayley.Projective.point_err`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.point_err).

## Sources

- [Noperthedron blueprint: chapters/certificates.tex, line 102](https://github.com/jcreedcmu/Noperthedron/blob/2a9baf700dd7f84176d40400c431b7ff6ba09545/blueprint/src/chapters/certificates.tex#L102)
