---
declaration: theorem
origin: cited
lean: Kourovka.«19.11».kourovka_19_11
statement: formalized
---

# Conjecture 19.11

> by E. Bertram
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v51), Problem 19.11.
>
> - [Py92] L. Pyber, *Finite groups have many conjugacy classes*,
>   J. London Math. Soc. (2), 46, no. 2 (1992), 239–249.
> - [BMT17] B. Baumeister, A. Maróti and H. P. Tong-Viet, *Finite groups have more conjugacy
>   classes*, Forum Math., 29, no. 2 (2017), 259–275.

*Quoted from [FormalConjectures/Kourovka/19_11.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/19_11.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«19.11».kourovka_19_11`

Open: stated without proof.

> Does there exist a constant $c$ such that the number of conjugacy classes in a finite group $G$
> is always at least $c\log_{2}|G|$?
>
> The constant is required to be positive: the bound is trivial for $c \leqslant 0$.
>
> The Editors' comment of 2021 in the notebook gives two weaker bounds. For some absolute
> $\varepsilon>0$, every finite group $G$ of order at least $3$ has at least
> $\varepsilon\log_{2}|G|/(\log_{2}\log_{2}|G|)^{8}$ conjugacy classes [Py92].
> For every $\varepsilon>0$ there exists $\delta>0$ such that every finite
> group $G$ of order at least $3$ has at least
> $\delta\log_{2}|G|/(\log_{2}\log_{2}|G|)^{3+\varepsilon}$ conjugacy classes [BMT17].

```lean
theorem kourovka_19_11 :
    ∃ c : ℝ, 0 < c ∧ ∀ (G : Type) (_ : Group G), Finite G →
      c * Real.logb 2 (Nat.card G : ℝ) ≤ (Nat.card (ConjClasses G) : ℝ)
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/19_11.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/19_11.lean#L51).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/19_11.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/19_11.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v51)
