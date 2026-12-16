---
declaration: lemma
origin: cited
lean: rdist_nonneg
statement: formalized
proof: formalized
---

# Distance nonnegative

If $X,Y$ are $G$-valued random variables, then

$$
d[X ;Y] \geq 0.
$$

## Depends on

Its statement uses no other node of the blueprint.

## Proof depends on

- [Distance controls entropy difference](ruzsa-diff.md)

## Proof

Immediate from [Distance controls entropy difference](ruzsa-diff.md).

## Lean

Formalized as [`rdist_nonneg`](https://teorth.github.io/pfr/docs/find/#doc/rdist_nonneg).

## Sources

- [Polynomial Freiman-Ruzsa blueprint: chapter/distance.tex, line 153](https://github.com/teorth/pfr/blob/f494b1178185ae80757f60a08276e1b2fbdbc66f/blueprint/src/chapter/distance.tex#L153)
