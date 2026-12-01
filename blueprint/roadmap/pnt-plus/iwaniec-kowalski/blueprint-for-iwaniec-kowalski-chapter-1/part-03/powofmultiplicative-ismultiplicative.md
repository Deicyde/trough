---
declaration: theorem
origin: cited
lean: ArithmeticFunction.powOfMultiplicative_isMultiplicative
statement: formalized
proof: formalized
---

# powOfMultiplicative-isMultiplicative

If $f$ is a multiplicative function, then so to is $n\mapsto f(n)^k$ for any $k\in\mathbb{N}$.

## Depends on

Its statement uses no other node of the blueprint.

## Proof

Note that $f(mn)^k=(f(m)f(n))^k=(f(m)^k)(f(n)^k)$.

## Lean

Formalized as [`ArithmeticFunction.powOfMultiplicative_isMultiplicative`](https://AlexKontorovich.github.io/PrimeNumberTheoremAnd/docs/find/#doc/ArithmeticFunction.powOfMultiplicative_isMultiplicative).

## Sources

- [PNT+ blueprint: PrimeNumberTheoremAnd/IwaniecKowalskiCh1.lean](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd/blob/471f10c8164d59ed782680c5cd5d884e632e43c9/PrimeNumberTheoremAnd/IwaniecKowalskiCh1.lean)
