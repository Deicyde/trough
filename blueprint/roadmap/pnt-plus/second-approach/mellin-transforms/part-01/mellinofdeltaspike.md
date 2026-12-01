---
declaration: theorem
origin: cited
lean: MellinOfDeltaSpike
statement: formalized
proof: formalized
---

# MellinOfDeltaSpike

For any $\epsilon>0$, the Mellin transform of $\nu_\epsilon$ is

$$
\mathcal{M}(\nu_\epsilon)(s) = \mathcal{M}(\nu)\left(\epsilon s\right).
$$

## Depends on

- [DeltaSpike](deltaspike.md)

## Proof

Substitute $y=x^{1/\epsilon}$, use Haar measure; direct calculation.

## Lean

Formalized as [`MellinOfDeltaSpike`](https://AlexKontorovich.github.io/PrimeNumberTheoremAnd/docs/find/#doc/MellinOfDeltaSpike).

## Sources

- [PNT+ blueprint: PrimeNumberTheoremAnd/MellinCalculus.lean](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd/blob/471f10c8164d59ed782680c5cd5d884e632e43c9/PrimeNumberTheoremAnd/MellinCalculus.lean)
