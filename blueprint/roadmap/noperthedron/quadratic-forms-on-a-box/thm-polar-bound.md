---
declaration: theorem
origin: cited
lean: Cayley.Polar.weight_mul, Cayley.Polar.slotWeight_nonneg, Cayley.Polar.cube_nonneg, Cayley.Polar.diagonal, Cayley.Projective.gap_bound
statement: formalized
proof: formalized
---

# Nonnegativity on the box

A passing test implies $g(p)\ge0$ throughout the box.

## Depends on

- [Corner interpolation](lem-lift-cube.md)
- [Packed Bernstein coefficients](lem-polar-packed.md)

## Proof

Write $p=\sum_i\lambda_i p_i$ by Lemma [Corner interpolation](lem-lift-cube.md). Let $a_d,b_d$ be the lower and upper endpoint weights for variable $d\in\{0,1,2\}$. The ternary digits $k_d$ of $k=e(i)+e(j)$ are $i_d+j_d$, since there is no carry. Thus every pair in slot $k$ has the same nonnegative weight

$$
\lambda_i\lambda_j=W_k=\prod_{d=0}^2 a_d^{2-k_d} b_d^{k_d}.
$$

Grouping the bilinear expansion by slot gives

$$
g(p)=\sum_{i,j}\lambda_i\lambda_j A(p_i,p_j)
=\sum_{k=0}^{26} W_k C_k\ge0.
$$

## Lean

Formalized as [`Cayley.Polar.weight_mul`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Polar.weight_mul), [`Cayley.Polar.slotWeight_nonneg`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Polar.slotWeight_nonneg), [`Cayley.Polar.cube_nonneg`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Polar.cube_nonneg), [`Cayley.Polar.diagonal`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Polar.diagonal), [`Cayley.Projective.gap_bound`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.gap_bound).

## Sources

- [Noperthedron blueprint: chapters/polybounds.tex, line 87](https://github.com/jcreedcmu/Noperthedron/blob/5ed2491642ba6eb31050116ce291229b2af6e2fb/blueprint/src/chapters/polybounds.tex#L87)
