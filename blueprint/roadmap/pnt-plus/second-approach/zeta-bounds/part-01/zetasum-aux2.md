---
declaration: lemma
origin: cited
lean: ZetaSum_aux2
statement: formalized
proof: formalized
---

# ZetaSum-aux2

Let $N$ be a natural number and $s\in \mathbb{C}$, $\Re(s)>1$. Then

$$
\sum_{N < n} \frac{1}{n^s} =  \frac{- N^{1-s}}{1-s} + \frac{-N^{-s}}{2}
+ s \int_N^\infty \frac{\lfloor x\rfloor + 1/2 - x}{x^{s+1}} \, dx.
$$

## Depends on

Its statement uses no other node of the blueprint.

## Proof depends on

- [ZetaSum-aux1](zetasum-aux1.md)

## Proof

Apply Lemma [ZetaSum-aux1](zetasum-aux1.md) with $a=N$ and $b\to \infty$.

## Lean

Formalized as [`ZetaSum_aux2`](https://AlexKontorovich.github.io/PrimeNumberTheoremAnd/docs/find/#doc/ZetaSum_aux2).

## Sources

- [PNT+ blueprint: PrimeNumberTheoremAnd/ZetaBounds.lean](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd/blob/471f10c8164d59ed782680c5cd5d884e632e43c9/PrimeNumberTheoremAnd/ZetaBounds.lean)
