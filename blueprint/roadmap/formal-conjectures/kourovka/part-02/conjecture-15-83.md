---
declaration: theorem
origin: cited
lean: Kourovka.«15.83».kourovka_15_83
statement: formalized
---

# Conjecture 15.83

> by Yu. V. Sosnovskiĭ
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 15.83.

*Quoted from [FormalConjectures/Kourovka/15_83.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/15_83.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«15.83».kourovka_15_83`

Open: stated without proof.

> (Yu. I. Merzlyakov). Does there exist a rational number $\alpha$ such that $|\alpha|<2$ and the
> matrices $\left(\begin{array}{cc}1&\alpha\\ 0&1\end{array}\right)$ and
> $\left(\begin{array}{cc}1&0\\ \alpha&1\end{array}\right)$ generate a free group?
>
> "Generate a free group" is read as "freely generate a free group of rank $2$": the homomorphism
> from the free group on two generators that sends them to the two matrices is injective. For
> $\alpha \neq 0$ the two matrices do not commute, so if the group they generate is free, it has
> rank $2$; free groups of finite rank are Hopfian, so the two matrices are then a free basis. For
> $\alpha = 0$ both matrices are the identity, and they generate the trivial group.

```lean
theorem kourovka_15_83 :
    ∃ α : ℚ, |α| < 2 ∧ Function.Injective (FreeGroup.lift ![upper α, lower α])
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/15_83.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/15_83.lean#L52).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/15_83.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/15_83.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
