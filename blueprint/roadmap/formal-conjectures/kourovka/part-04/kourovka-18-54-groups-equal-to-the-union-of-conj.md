---
declaration: theorem
origin: cited
lean: Kourovka.«18.54».kourovka_18_54
statement: formalized
---

# Kourovka 18.54: Groups equal to the union of conjugates of a proper finite nonabelian simple subgroup

> Can a group $G$ be equal to the union of all conjugates $\bigcup_{g \in G} g H g^{-1}$ of a
> proper finite nonabelian simple subgroup $H < G$?
>
> This problem was posed by G. Cutolo.
>
> *References:*
> - [The Kourovka Notebook](https://arxiv.org/abs/1401.0300) (Problem 18.54, 21st ed., 2026)
> - [Kourovka Notebook website](https://kourovkanotebookorg.wordpress.com/)

*Quoted from [FormalConjectures/Kourovka/18_54.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/18_54.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 4 test statements and 1 API statement, counted here but not shown.

## `Kourovka.«18.54».kourovka_18_54`

Open: stated without proof.

> Can a group $G$ be equal to the union of all conjugates $\bigcup_{g \in G} g H g^{-1}$ of a
> proper finite nonabelian simple subgroup $H < G$?
>
> The unrefereed preprint arXiv:2612.16894 claims an affirmative answer: for infinitely many
> primes $q$ there is a countably infinite simple group that is the union of the conjugates of a
> proper subgroup isomorphic to $\operatorname{PSL}_2(q)$ ([I. S. N. Mongo, *Centralizers in
> locally finite simple groups and coverings by finite simple subgroups*, arXiv:2612.16894,
> Theorem 7.1](https://arxiv.org/abs/2612.16894)). Kourovka Notebook v52 (Dec 14, 2026) still
> lists Problem 18.54 as open.

```lean
theorem kourovka_18_54 :
    ∃ (G : Type) (_ : Group G) (H : Subgroup G),
        H < ⊤ ∧ Finite H ∧ IsSimpleGroup H ∧ (¬ ∀ a b : H, a * b = b * a) ∧
        unionOfConjugates H = Set.univ
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/18_54.lean, line 66](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/18_54.lean#L66).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/18_54.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/18_54.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300)
