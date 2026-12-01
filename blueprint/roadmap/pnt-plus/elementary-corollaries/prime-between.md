---
declaration: corollary
origin: cited
lean: prime_between
statement: formalized
proof: formalized
---

# prime-between

For every $\varepsilon>0$, there is a prime between $x$ and $(1+\varepsilon)x$ for all sufficiently large $x$.

## Depends on

Its statement uses no other node of the blueprint.

## Proof depends on

- [pi-alt](pi-alt.md)

## Proof

Use Corollary [pi-alt](pi-alt.md) to show that $\pi((1+\varepsilon)x) - \pi(x)$ goes to infinity as $x \to \infty$.

## Lean

Formalized as [`prime_between`](https://AlexKontorovich.github.io/PrimeNumberTheoremAnd/docs/find/#doc/prime_between).

## Sources

- [PNT+ blueprint: PrimeNumberTheoremAnd/Consequences.lean](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd/blob/471f10c8164d59ed782680c5cd5d884e632e43c9/PrimeNumberTheoremAnd/Consequences.lean)
