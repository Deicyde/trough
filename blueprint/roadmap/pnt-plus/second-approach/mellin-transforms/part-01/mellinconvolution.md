---
declaration: definition
origin: cited
lean: MellinConvolution
statement: formalized
---

# MellinConvolution

Let $f$ and $g$ be functions from $\mathbb{R}_{>0}$ to $\mathbb{C}$. Then we define the Mellin convolution of $f$ and $g$ to be the function $f\ast g$ from $\mathbb{R}_{>0}$ to $\mathbb{C}$ defined by

$$
(f\ast g)(x) = \int_0^\infty f(y)g(x/y)\frac{dy}{y}.
$$

## Depends on

Its statement uses no other node of the blueprint.

## Lean

Formalized as [`MellinConvolution`](https://AlexKontorovich.github.io/PrimeNumberTheoremAnd/docs/find/#doc/MellinConvolution).

## Sources

- [PNT+ blueprint: PrimeNumberTheoremAnd/MellinCalculus.lean](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd/blob/471f10c8164d59ed782680c5cd5d884e632e43c9/PrimeNumberTheoremAnd/MellinCalculus.lean)
