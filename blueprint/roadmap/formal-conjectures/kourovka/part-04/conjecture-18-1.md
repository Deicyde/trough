---
declaration: theorem
origin: cited
lean: Kourovka.«18.1».kourovka_18_1
statement: formalized
---

# Conjecture 18.1

> by I. M. Isaacs
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 18.1.
>
> - [Am24] M. Amiri, *On a bijection between a finite group and cyclic group*,
>   J. Pure Appl. Algebra 228 (2024), no. 7, 107632,
>   [doi:10.1016/j.jpaa.2024.107632](https://doi.org/10.1016/j.jpaa.2024.107632),
>   [arXiv:2002.11455](https://arxiv.org/abs/2002.11455).

*Quoted from [FormalConjectures/Kourovka/18_1.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/18_1.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `Kourovka.«18.1».kourovka_18_1`

Solved: stated here without proof.

> Let $G$ be a group of finite order $n$. Is there always a bijection $f$ from $G$ onto a cyclic
> group of order $n$ such that, for every $x \in G$, the order of $x$ divides the order of $f(x)$?
>
> The answer is yes, by Amiri [Am24]. For solvable $G$ an affirmative answer was given by
> F. Ladisch in a [MathOverflow answer](https://mathoverflow.net/a/107395).
>
> The cyclic group `H` is not given an order explicitly: since $f$ is a bijection, `H` has the same
> order $n$ as $G$.

```lean
theorem kourovka_18_1 :
    ∀ (G : Type) (_ : Group G), Finite G → ∃ (H : Type) (_ : Group H), IsCyclic H ∧
      ∃ f : G → H, Function.Bijective f ∧ ∀ x : G, orderOf x ∣ orderOf (f x)
```

Category `research solved`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/18_1.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/18_1.lean#L48).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/18_1.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/18_1.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
