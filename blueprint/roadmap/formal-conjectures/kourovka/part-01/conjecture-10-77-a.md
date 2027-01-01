---
declaration: theorem
origin: cited
lean: Kourovka.«10.77a».kourovka_10_77a
statement: formalized
---

# Conjecture 10.77(a)

> by V. P. Shunkov
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 10.77.

*Quoted from [FormalConjectures/Kourovka/10_77a.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/10_77a.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«10.77a».kourovka_10_77a`

Open: stated without proof.

> Suppose that $G$ is a periodic group containing an elementary abelian subgroup $R$ of order 4.
> Must $G$ be locally finite if $C_{G}(R)$ is finite?
>
> Remark of 1999: P. V. Shumyatsky (Quart. J. Math. Oxford (2), 49, no. 196 (1998), 491–499) gave
> a positive answer in the case where $G$ is residually finite. Part (b) is not stated here.
>
> A subgroup of order $4$ in which every element satisfies $x^2=1$ is elementary abelian. A group is
> locally finite if every finitely generated subgroup is finite.

```lean
theorem kourovka_10_77a :
    ∀ (G : Type) (_ : Group G), IsMulTorsion G → ∀ R : Subgroup G, Nat.card R = 4 →
      (∀ x ∈ R, x ^ 2 = 1) → Finite (Subgroup.centralizer (R : Set G)) →
        ∀ s : Finset G, Finite (Subgroup.closure (s : Set G))
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/10_77a.lean, line 42](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/10_77a.lean#L42).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/10_77a.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/10_77a.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
