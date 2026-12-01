---
declaration: theorem
origin: cited
lean: ArithmeticFunction.LSeries.term_isMultiplicative_if_fun_isMultiplicative
statement: formalized
proof: formalized
---

# LSeries.term-isMultiplicative-if-fun-isMultiplicative

If $f$ is a multiplicative function, then so to is $n\mapsto f(n)/n^s$.

## Depends on

Its statement uses no other node of the blueprint.

## Proof

Note that $f(mn)/(mn)^s=f(m)f(n)/(m^sn^s)=(f(m)/m^s)(f(n)/n^s)$.

## Lean

Formalized as [`ArithmeticFunction.LSeries.term_isMultiplicative_if_fun_isMultiplicative`](https://AlexKontorovich.github.io/PrimeNumberTheoremAnd/docs/find/#doc/ArithmeticFunction.LSeries.term_isMultiplicative_if_fun_isMultiplicative).

## Sources

- [PNT+ blueprint: PrimeNumberTheoremAnd/IwaniecKowalskiCh1.lean](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd/blob/471f10c8164d59ed782680c5cd5d884e632e43c9/PrimeNumberTheoremAnd/IwaniecKowalskiCh1.lean)
