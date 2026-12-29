---
declaration: definition
origin: cited
lean: KLDiv
statement: formalized
---

# Kullback–Leibler divergence

If $X,Y$ are two $G$-valued random variables, the Kullback–Leibler divergence is defined as

$$
D_{KL}(X\Vert Y) := \sum_x \mathbf{P}(X=x) \log \frac{\mathbf{P}(X=x)}{\mathbf{P}(Y=x)}.
$$

## Depends on

Its statement uses no other node of the blueprint.

## Lean

Formalized as [`KLDiv`](https://teorth.github.io/pfr/docs/find/#doc/KLDiv).

## Sources

- [Polynomial Freiman-Ruzsa blueprint: chapter/further_improvement.tex, line 7](https://github.com/teorth/pfr/blob/52454fd707e7257b7c404423193ea2531c6509ff/blueprint/src/chapter/further_improvement.tex#L7)
