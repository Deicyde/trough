---
declaration: theorem
origin: cited
lean: Kourovka.«20.70b».kourovka_20_70b
statement: formalized
---

# Conjecture 20.70(b)

> by A. Yu. Olshanskii
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 20.70.

*Quoted from [FormalConjectures/Kourovka/20_70b.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/20_70b.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«20.70b».kourovka_20_70b`

Open: stated without proof.

> As a strengthening of the Burnside restriction, for every pair $(k,n)$ of positive integers, let a
> group $G$ satisfy condition $C_{k,n}$ if every $k$-generated subgroup of $G$ is finite of order at
> most $n$. Is it true that for any $n$ the condition $C_{2,n}$ implies local finiteness?
>
> (For example, all groups with condition $C_{2,20}$ are metabelian, and therefore locally finite.)
> Parts (a) and (c) are not stated here. A group is locally finite if every finitely generated
> subgroup is finite.

```lean
theorem kourovka_20_70b :
    ∀ (n : ℕ) (G : Type) (_ : Group G),
      (∀ a b : G, Finite (Subgroup.closure {a, b}) ∧ Nat.card (Subgroup.closure {a, b}) ≤ n) →
        ∀ s : Finset G, Finite (Subgroup.closure (s : Set G))
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/20_70b.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/20_70b.lean#L41).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/20_70b.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/20_70b.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
