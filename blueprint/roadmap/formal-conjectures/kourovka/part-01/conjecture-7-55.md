---
declaration: theorem
origin: cited
lean: Kourovka.«7.55».kourovka_7_55
statement: formalized
---

# Conjecture 7.55

> by N. S. Chernikov
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 7.55.

*Quoted from [FormalConjectures/Kourovka/7_55.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/7_55.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«7.55».kourovka_7_55`

Open: stated without proof.

> Is it true that a group which is a product of two almost abelian subgroups is almost soluble?
>
> A group is almost abelian (almost soluble) if it has an abelian (soluble) subgroup of finite
> index. The group $G$ is the product of the subgroups $A$ and $B$ if every element of $G$ is
> $ab$ with $a\in A$ and $b\in B$.

```lean
theorem kourovka_7_55 :
    ∀ (G : Type) (_ : Group G) (A B : Subgroup G),
      (∃ K : Subgroup G, K ≤ A ∧ K.relIndex A ≠ 0 ∧ ∀ x ∈ K, ∀ y ∈ K, x * y = y * x) →
      (∃ K : Subgroup G, K ≤ B ∧ K.relIndex B ≠ 0 ∧ ∀ x ∈ K, ∀ y ∈ K, x * y = y * x) →
      (∀ g : G, ∃ a ∈ A, ∃ b ∈ B, g = a * b) →
        ∃ K : Subgroup G, K.FiniteIndex ∧ Group.IsSolvable K
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/7_55.lean, line 39](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/7_55.lean#L39).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/7_55.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/7_55.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
