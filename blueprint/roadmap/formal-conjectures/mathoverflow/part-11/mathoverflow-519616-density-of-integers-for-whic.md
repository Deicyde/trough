---
declaration: theorem
origin: cited
lean: Mathoverflow519616.mathoverflow_519616, Mathoverflow519616.mathoverflow_519616.variants.zero_density
statement: formalized
---

# Mathoverflow 519616: Density of integers for which the predecessor is a sum of distinct divisors

> Let $\mathcal S$ be the set of positive integers $n$ such that $n-1$ is a sum of distinct
> positive divisors of $n$. This set contains the practical numbers, which have density zero, and
> is contained in the set of $n$ with $\sigma(n)\ge 2n-1$. The question asks about the asymptotic
> density of $\mathcal S$.
>
> *References:*
> - [mathoverflow/519616](https://mathoverflow.net/questions/519616).
> - Asked by [*G. Melfi*](https://mathoverflow.net/users/117920/g-melfi).

*Quoted from [FormalConjectures/Mathoverflow/519616.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519616.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Mathoverflow519616.mathoverflow_519616`

Open: stated without proof.

> Does $\mathcal S$ have positive lower asymptotic density?

```lean
theorem mathoverflow_519616 : 0 < S.lowerDensity
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/519616.lean, line 43](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519616.lean#L43).

## `Mathoverflow519616.mathoverflow_519616.variants.zero_density`

Open: stated without proof.

> Does $\mathcal S$ have asymptotic density zero?

```lean
theorem mathoverflow_519616.variants.zero_density : S.HasDensity 0
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/519616.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519616.lean#L48).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/519616.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519616.lean)
- [mathoverflow/519616](https://mathoverflow.net/questions/519616)
