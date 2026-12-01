---
declaration: theorem
origin: cited
lean: norm_zeta_strict_mono_ofReal
statement: formalized
proof: formalized
---

# norm-zeta-strict-mono-ofReal

If $a,b\in\mathbb{R}$ with $1\lt b\lt a$, then

$$
|\zeta(a)|<|\zeta(b)|.
$$

## Depends on

Its statement uses no other node of the blueprint.

## Proof

Expand out $\zeta$ as a summation (we can do this as we are in the region of convergence) and ignore the norm as every term is positive and real. Comparing term by term proves the result.

## Lean

Formalized as [`norm_zeta_strict_mono_ofReal`](https://AlexKontorovich.github.io/PrimeNumberTheoremAnd/docs/find/#doc/norm_zeta_strict_mono_ofReal).

## Sources

- [PNT+ blueprint: PrimeNumberTheoremAnd/StrongPNT.lean](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd/blob/471f10c8164d59ed782680c5cd5d884e632e43c9/PrimeNumberTheoremAnd/StrongPNT.lean)
