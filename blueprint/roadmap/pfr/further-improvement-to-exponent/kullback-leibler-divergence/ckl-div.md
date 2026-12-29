---
declaration: definition
origin: cited
lean: condKLDiv
statement: formalized
---

# Conditional Kullback–Leibler divergence

If $X,Y,Z$ are random variables, with $X,Z$ defined on the same sample space, we define

$$
D_{KL}(X|Z \Vert  Y) := \sum_z \mathbf{P}(Z=z) D_{KL}( (X|Z=z) \Vert  Y).
$$

## Depends on

- [Kullback–Leibler divergence](kl-div.md)

## Lean

Formalized as [`condKLDiv`](https://teorth.github.io/pfr/docs/find/#doc/condKLDiv).

## Sources

- [Polynomial Freiman-Ruzsa blueprint: chapter/further_improvement.tex, line 65](https://github.com/teorth/pfr/blob/52454fd707e7257b7c404423193ea2531c6509ff/blueprint/src/chapter/further_improvement.tex#L65)
