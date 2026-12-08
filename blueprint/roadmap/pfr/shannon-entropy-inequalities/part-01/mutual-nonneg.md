---
declaration: lemma
origin: cited
lean: ProbabilityTheory.mutualInfo_nonneg
statement: formalized
proof: formalized
---

# Nonnegativity of mutual information

We have $\mathbb{I}[X:Y] \geq 0$.

## Depends on

Its statement uses no other node of the blueprint.

## Proof depends on

- [Concavity](../../applications-of-jensens-inequality/concave.md)
- [Alternative formulae for mutual information](alternative-mutual.md)

## Proof

An application of jensen's inequality and [Concavity](../../applications-of-jensens-inequality/concave.md) and [Alternative formulae for mutual information](alternative-mutual.md).

## Lean

Formalized as [`ProbabilityTheory.mutualInfo_nonneg`](https://teorth.github.io/pfr/docs/find/#doc/ProbabilityTheory.mutualInfo_nonneg).

## Sources

- [Polynomial Freiman-Ruzsa blueprint: chapter/entropy.tex, line 185](https://github.com/teorth/pfr/blob/33488bffbe72da5f8939701e89d1ccc0d6954ce6/blueprint/src/chapter/entropy.tex#L185)
