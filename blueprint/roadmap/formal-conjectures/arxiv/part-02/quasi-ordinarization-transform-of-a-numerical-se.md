---
declaration: theorem
origin: cited
lean: Arxiv.«2012.05075».numSemigroups_fibonacci_lt
statement: formalized
---

# Quasi-ordinarization transform of a numerical semigroup

> *Reference:* [arXiv:2012.05075](https://arxiv.org/abs/2012.05075)
> **Quasi-ordinarization transform of a numerical semigroup**
> by *Maria Bras-Amorós, Hebert Pérez-Rosés, José Miguel Serradilla-Merinero*

*Quoted from [FormalConjectures/Arxiv/2012.05075/NumericalSemigroupGenus.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2012.05075/NumericalSemigroupGenus.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2012.05075».numSemigroups_fibonacci_lt`

Open: stated without proof.

> **Bras-Amorós conjecture** in the strict form stated in the cited paper (p. 2). For $g > 2$,
> the number of numerical semigroups of genus $g$ is strictly greater than the sum of the numbers for
> genus $g - 1$ and $g - 2$. At $g = 2$ equality holds, since $n_2 = 2 = n_1 + n_0$.

```lean
theorem numSemigroups_fibonacci_lt (g : ℕ) (hg : 2 < g) :
    numSemigroups (g - 1) + numSemigroups (g - 2) < numSemigroups g
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Arxiv/2012.05075/NumericalSemigroupGenus.lean, line 43](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2012.05075/NumericalSemigroupGenus.lean#L43).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2012.05075/NumericalSemigroupGenus.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2012.05075/NumericalSemigroupGenus.lean)
- [arXiv:2012.05075](https://arxiv.org/abs/2012.05075)
