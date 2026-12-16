---
declaration: definition
origin: cited
lean: condRuzsaDist
statement: formalized
---

# Conditioned Ruzsa distance

If $(X, Z)$ and $(Y, W)$ are random variables (where $X$ and $Y$ are $G$-valued) we define

$$
d[X  | Z; Y | W] := \sum_{z,w}  \mathbb{P}[Z=z]  \mathbb{P}[W=w] d[(X|Z=z); (Y|(W=w))].
$$

similarly

$$
d[X ; Y | W] := \sum_{w}  \mathbb{P}[W=w] d[X ; (Y|(W=w))].
$$

## Depends on

- [Ruzsa distance](ruz-dist-def.md)

## Lean

Formalized as [`condRuzsaDist`](https://teorth.github.io/pfr/docs/find/#doc/condRuzsaDist).

## Sources

- [Polynomial Freiman-Ruzsa blueprint: chapter/distance.tex, line 222](https://github.com/teorth/pfr/blob/f494b1178185ae80757f60a08276e1b2fbdbc66f/blueprint/src/chapter/distance.tex#L222)
