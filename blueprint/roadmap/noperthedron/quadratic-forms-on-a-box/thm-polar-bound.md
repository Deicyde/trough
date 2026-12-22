---
declaration: theorem
origin: cited
lean: Cayley.Polar.diagonal, Cayley.Projective.gap_bound
statement: formalized
proof: formalized
---

# Copositivity certificate

A passing test implies $g(p)\ge0$ throughout the box.

## Depends on

- [Corner interpolation](lem-lift-cube.md)
- [Packed corner pairs](lem-polar-packed.md)

## Proof

Write $p=\sum_i\lambda_i p_i$ by Lemma [Corner interpolation](lem-lift-cube.md). Then

$$
g(p)=\sum_{i,j}\lambda_i\lambda_j A(p_i,p_j)\ge0.
$$

In fact the matrix of corner pairs is copositive, meaning that its quadratic form is nonnegative for all nonnegative weights. Entrywise nonnegativity suffices here. This stronger condition can reject some nonnegative quadratics, but every witness in the certificate passes.

## Lean

Formalized as [`Cayley.Polar.diagonal`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Polar.diagonal), [`Cayley.Projective.gap_bound`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.gap_bound).

## Sources

- [Noperthedron blueprint: chapters/polybounds.tex, line 80](https://github.com/jcreedcmu/Noperthedron/blob/8de0a8066cfb07024a955184c1558d2c3eb0e1db/blueprint/src/chapters/polybounds.tex#L80)
