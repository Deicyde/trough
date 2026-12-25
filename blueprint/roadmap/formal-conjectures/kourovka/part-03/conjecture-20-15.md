---
declaration: theorem
origin: cited
lean: Kourovka.«20.15».kourovka_20_15
statement: formalized
---

# Conjecture 20.15

> by G.M.Bergman
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v50)

*Quoted from [FormalConjectures/Kourovka/20_15.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/20_15.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«20.15».kourovka_20_15`

Open: stated without proof.

> Let $\kappa$ be an infinite cardinal. If residually finite group $G$ is embeddable in the full permutation group of a set of cardinality $\kappa$, must it be embeddable in the direct product of $\kappa$ finite groups?
>
> The converse is true: any such direct product is residually finite and embeddable in the indicated permutation group. Also, the statement asked for becomes true if one replaces "direct product of $2^\kappa$ finite groups", since $G$ has cardinality at most $2^\kappa$, hence homomorphisms to that many finite groups can be chosen which, together, separate each element of $G$ from $e$.
>
> See (G.M. Bergman, Indag. Math., 18 (2007), 349-403)

```lean
theorem kourovka_20_15 : ∀ (G : Type*) (s : Type*), [Group G] → Infinite s → Group.ResiduallyFinite G
    → (∃ f : G →* Equiv.Perm s, Function.Injective f) →
    ∃ H : s → FiniteGrp, ∃ ψ : G →* Π ι, H ι, Function.Injective ψ
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/20_15.lean, line 38](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/20_15.lean#L38).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/20_15.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/20_15.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v50)
