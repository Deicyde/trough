---
declaration: lemma
origin: cited
lean: rdist_zero_eq_half_ent
statement: formalized
proof: formalized
---

# Distance from zero

If $X$ is a $G$-valued random variable and $0$ is the random variable taking the value $0$ everywhere then

$$
d[X;0]=\mathbb{H}(X)/2.
$$

## Depends on

- [Ruzsa distance](ruz-dist-def.md)

## Proof

This is an immediate consequence of the definitions and $X-0\equiv X$ and $\mathbb{H}(0)=0$.

## Lean

Formalized as [`rdist_zero_eq_half_ent`](https://teorth.github.io/pfr/docs/find/#doc/rdist_zero_eq_half_ent).

## Sources

- [Polynomial Freiman-Ruzsa blueprint: chapter/distance.tex, line 94](https://github.com/teorth/pfr/blob/52454fd707e7257b7c404423193ea2531c6509ff/blueprint/src/chapter/distance.tex#L94)
