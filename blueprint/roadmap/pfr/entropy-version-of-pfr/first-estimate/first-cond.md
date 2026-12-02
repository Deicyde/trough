---
declaration: lemma
origin: cited
lean: condRuzsaDist_of_sums_ge
statement: formalized
proof: formalized
---

# Lower bound on conditional distances

We have

$$
\begin{aligned}
& d[X_1|X_1+\tilde X_2; X_2|X_2+\tilde X_1]  \\  & \qquad\quad \geq k - \eta (d[X^0_1; X_1 | X_1 + \tilde X_2] - d[X^0_1; X_1]) \\
& \qquad\qquad\qquad\qquad  - \eta(d[X^0_2; X_2 | X_2 + \tilde X_1] - d[X^0_2; X_2]).
\end{aligned}
$$

## Depends on

Its statement uses no other node of the blueprint.

## Proof depends on

- [Conditional distance lower bound](../basic-facts-about-minimizers/cond-distance-lower.md)

## Proof

Immediate from [Conditional distance lower bound](../basic-facts-about-minimizers/cond-distance-lower.md).

## Lean

Formalized as [`condRuzsaDist_of_sums_ge`](https://teorth.github.io/pfr/docs/find/#doc/condRuzsaDist_of_sums_ge).

## Sources

- [Polynomial Freiman-Ruzsa blueprint: chapter/entropy_pfr.tex, line 103](https://github.com/teorth/pfr/blob/e41b48166c47ec1bbd9af95cb500a8f69b7bd7a8/blueprint/src/chapter/entropy_pfr.tex#L103)
