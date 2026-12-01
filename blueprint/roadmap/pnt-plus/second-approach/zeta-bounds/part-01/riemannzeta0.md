---
declaration: definition
origin: cited
lean: riemannZeta0
statement: formalized
---

# riemannZeta0

For any natural $N\ge1$, we define

$$
\zeta_0(N,s) :=
\sum_{1\le n \le N} \frac1{n^s}
+
\frac{- N^{1-s}}{1-s} + \frac{-N^{-s}}{2} + s \int_N^\infty \frac{\lfloor x\rfloor + 1/2 - x}{x^{s+1}} \, dx
$$

## Depends on

Its statement uses no other node of the blueprint.

## Lean

Formalized as [`riemannZeta0`](https://AlexKontorovich.github.io/PrimeNumberTheoremAnd/docs/find/#doc/riemannZeta0).

## Sources

- [PNT+ blueprint: PrimeNumberTheoremAnd/ZetaBounds.lean](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd/blob/471f10c8164d59ed782680c5cd5d884e632e43c9/PrimeNumberTheoremAnd/ZetaBounds.lean)
