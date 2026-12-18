---
declaration: theorem
origin: cited
lean: Kourovka.«21.89».kourovka_21_89
statement: formalized
---

# Conjecture 21.89

> by D. MacHale
>
> *References:*
> - [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v50), Problem 21.89.
> - [OEIS A046668](https://oeis.org/A046668)
> - R. Heffernan and D. MacHale, *The genesis of a conjecture in number theory*,
>   Irish Math. Soc. Bull. 93 (2024), 39–41,
>   [doi:10.33232/BIMS.0093.39.41](https://doi.org/10.33232/BIMS.0093.39.41).

*Quoted from [FormalConjectures/Kourovka/21_89.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/21_89.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«21.89».kourovka_21_89`

Open: stated without proof.

> For $n>39$, is it true that the number of conjugacy classes in the symmetric group $S_n$ of
> degree $n$ is never a divisor of the order of $S_n$? In other words, is it true that, for
> $n>39$, the number $p(n)$ of integer partitions of $n$ is never a divisor of $n!$?

```lean
theorem kourovka_21_89 :
    ∀ n > 39, ¬ (Nat.partitionNumber n) ∣ n.factorial
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/21_89.lean, line 43](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/21_89.lean#L43).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/21_89.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/21_89.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v50)
