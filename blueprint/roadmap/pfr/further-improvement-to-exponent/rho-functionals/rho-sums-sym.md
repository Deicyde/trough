---
declaration: lemma
origin: cited
lean: rho_of_sum_le
statement: formalized
proof: formalized
---

# Rho and sums, symmetrized

If $X,Y$ are independent, then

$$
\rho(X+Y) \leq \frac{1}{2}(\rho(X)+\rho(Y) + d[X;Y]).
$$

## Depends on

Its statement uses no other node of the blueprint.

## Proof depends on

- [Rho and sums](rho-sums.md)

## Proof

Apply [Rho and sums](rho-sums.md) for $(X,Y)$ and $(Y,X)$ and take their average.

## Lean

Formalized as [`rho_of_sum_le`](https://teorth.github.io/pfr/docs/find/#doc/rho_of_sum_le).

## Sources

- [Polynomial Freiman-Ruzsa blueprint: chapter/further_improvement.tex, line 195](https://github.com/teorth/pfr/blob/33488bffbe72da5f8939701e89d1ccc0d6954ce6/blueprint/src/chapter/further_improvement.tex#L195)
