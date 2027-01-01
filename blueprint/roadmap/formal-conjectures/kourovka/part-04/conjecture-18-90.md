---
declaration: theorem
origin: cited
lean: Kourovka.«18.90».kourovka_18_90
statement: formalized
---

# Conjecture 18.90

> by S. Sidki
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 18.90.

*Quoted from [FormalConjectures/Kourovka/18_90.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/18_90.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«18.90».kourovka_18_90`

Open: stated without proof.

> Prove that the group $Y(m,n)=\langle a_{1},a_{2},\dots,a_{m}\mid a_{k}^{n}=1\text{ }(1\leqslant
> k\leqslant m)\text{, }(a_{k}^{i}a_{l}^{i})^{2}=e\text{ }(1\leqslant k\lt l\leqslant m\text{,
> }1\leqslant i\leqslant\frac{n}{2})\rangle$ is finite for every pair $(m,n)$.
>
> Here $n\geqslant 1$; for $n=0$ the presentation gives the free group of rank $m$.

```lean
theorem kourovka_18_90 :
    ∀ m n : ℕ, 0 < n → Finite (PresentedGroup (relators m n))
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/18_90.lean, line 46](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/18_90.lean#L46).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/18_90.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/18_90.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
