---
declaration: theorem
origin: cited
lean: Kourovka.«19.12».kourovka_19_12
statement: formalized
---

# Conjecture 19.12

> by M. Bezerra, Z. Halasi, A. Maróti, S. Sidki
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 19.12.

*Quoted from [FormalConjectures/Kourovka/19_12.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/19_12.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«19.12».kourovka_19_12`

Open: stated without proof.

> A finite group $G$ is called conjugacy-expansive if for every normal subset $N$ and conjugacy
> class $C$ of $G$ the normal set $NC$ contains at least as many conjugacy classes of $G$ as $N$
> does. Is it true that every finite simple group is conjugacy-expansive?
>
> For an abelian group every conjugacy class has one element and $|NC| = |N|$, so the question is
> about non-abelian simple groups.

```lean
theorem kourovka_19_12 :
    ∀ (G : Type) (_ : Group G), Finite G → IsSimpleGroup G → IsConjugacyExpansive G
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/19_12.lean, line 55](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/19_12.lean#L55).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/19_12.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/19_12.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
