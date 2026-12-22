---
declaration: definition
origin: cited
lean: DirichletCharacter
statement: formalized
---

# dirichlet-character

A *Dirichlet character* modulo $N$ with values in a commutative ring $R$ is a multiplicative character of $(\mathbb{Z}/N\mathbb{Z})^\times$ with values in $R^\times$, extended by zero to all of $\mathbb{Z}/N\mathbb{Z}$. A character $\chi$ modulo $N > 1$ is *even* if $\chi(-1) = 1$ and *odd* if $\chi(-1) = -1$. In this chapter the modulus is the odd prime $p$, in which case every nontrivial character is primitive and exactly $(p-1)/2$ of the characters are odd.

## Depends on

Its statement uses no other node of the blueprint.

## Lean

Formalized as [`DirichletCharacter`](https://riccardobrasca.github.io/KummerCriterion/docs/find/#doc/DirichletCharacter).

## Sources

- [Kummer's criterion blueprint: subsections/hminus-formula.tex, line 15](https://github.com/riccardobrasca/KummerCriterion/blob/624f47eb995c4a6c19b784c1dd73029c6fd10d31/blueprint/src/subsections/hminus-formula.tex#L15)
