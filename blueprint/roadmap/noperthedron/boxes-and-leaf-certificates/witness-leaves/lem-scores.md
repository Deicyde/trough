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

Pack each coordinate of the 90 tabulated vertices with weights $T^i$ for $T=2^{128}$. By linearity, one dot product gives the packed scores. Subtract these from the packed threshold, which is $q$ in each slot, or $q-2E$ at contact with the paired vertex exempted. In integer units the checker bounds each difference in absolute value by a number strictly below $T/2$. Adding $T/2$ per slot makes the high bit a sign test, as in Lemma [Packed Bernstein coefficients](../../quadratic-forms-on-a-box/lem-polar-packed.md). Each score changes by at most $E$ under the coordinate errors. The vertex numerators are multiples of eight, so the blend is exact on the stored grid. Its error is a convex combination of endpoint errors.

## Lean

Formalized as [`Cayley.Checker.supports`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Checker.supports), [`Cayley.quick_bit`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.quick_bit), [`Cayley.Projective.scores`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.scores), [`Cayley.blendS_err`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.blendS_err), [`Cayley.Projective.point_err`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.point_err).

## Sources

- [Noperthedron blueprint: chapters/certificates.tex, line 102](https://github.com/jcreedcmu/Noperthedron/blob/5ed2491642ba6eb31050116ce291229b2af6e2fb/blueprint/src/chapters/certificates.tex#L102)
