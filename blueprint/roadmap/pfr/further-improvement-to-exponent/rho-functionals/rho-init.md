---
declaration: lemma
origin: cited
lean: rho_of_uniform
statement: formalized
proof: formalized
---

# rho-init

We have $\rho(U_A) = 0$.

## Depends on

- [Rho functional](rho-def.md)

## Proof depends on

- [Rho minus non-negative](rhominus-nonneg.md)

## Proof

$\rho^-(U_A)\le 0$ by the choice $T=0$. The claim then follows from [Rho minus non-negative](rhominus-nonneg.md).

## Lean

Formalized as [`rho_of_uniform`](https://teorth.github.io/pfr/docs/find/#doc/rho_of_uniform).

## Sources

- [Polynomial Freiman-Ruzsa blueprint: chapter/further_improvement.tex, line 121](https://github.com/teorth/pfr/blob/52454fd707e7257b7c404423193ea2531c6509ff/blueprint/src/chapter/further_improvement.tex#L121)
