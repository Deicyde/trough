---
declaration: lemma
origin: cited
lean: LogDerivZetaHolcLargeT9
statement: formalized
proof: formalized
---

# LogDerivZetaHolcLargeT9

There is an $A>0$ so that for all $T>3$, the function $\frac {\zeta'}{\zeta}(s)$ is holomorphic on $\{1-A/\log^9 T \le \Re s \le 2, |\Im s|\le T \}\setminus\{1\}$.

## Depends on

Its statement uses no other node of the blueprint.

## Proof depends on

- [ZetaZeroFree9](zetazerofree9.md)
- [ZetaNoZerosInBox](zetanozerosinbox.md)

## Proof

The derivative of $\zeta$ is holomorphic away from $s=1$; the denominator $\zeta(s)$ is nonzero in this range by Lemma [ZetaZeroFree9](zetazerofree9.md).

## Lean

Formalized as [`LogDerivZetaHolcLargeT9`](https://AlexKontorovich.github.io/PrimeNumberTheoremAnd/docs/find/#doc/LogDerivZetaHolcLargeT9).

## Sources

- [PNT+ blueprint: PrimeNumberTheoremAnd/ZetaBounds.lean](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd/blob/471f10c8164d59ed782680c5cd5d884e632e43c9/PrimeNumberTheoremAnd/ZetaBounds.lean)
