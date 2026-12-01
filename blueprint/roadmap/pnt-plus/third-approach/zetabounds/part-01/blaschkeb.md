---
declaration: definition
origin: cited
lean: BlaschkeB
statement: formalized
---

# BlaschkeB

Let $0 < r < R < 1$, and $f:\mathbb{C}\to\mathbb{C}$ be analytic $\overline{\mathbb{D}_1}$ with $f(0)\neq 0$. We define a function $B_f:\mathbb{C}\to\mathbb{C}$ as follows.

$$
B_f(z)=C_f(z)\prod_{\rho\in\mathcal{K}_f(r)}
\left(R-\frac{z\overline{\rho}}{R}\right)^{m_f(\rho)}
$$

## Depends on

- [CFunction](cfunction.md)
- [SetOfZeros](setofzeros.md)

## Lean

Formalized as [`BlaschkeB`](https://AlexKontorovich.github.io/PrimeNumberTheoremAnd/docs/find/#doc/BlaschkeB).

## Sources

- [PNT+ blueprint: PrimeNumberTheoremAnd/StrongPNT.lean](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd/blob/471f10c8164d59ed782680c5cd5d884e632e43c9/PrimeNumberTheoremAnd/StrongPNT.lean)
