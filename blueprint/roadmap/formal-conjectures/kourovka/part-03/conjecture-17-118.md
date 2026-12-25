---
declaration: theorem
origin: cited
lean: Kourovka.«17.118».kourovka_17_118
statement: formalized
---

# Conjecture 17.118

> by E. I. Khukhro
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 17.118.

*Quoted from [FormalConjectures/Kourovka/17_118.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/17_118.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«17.118».kourovka_17_118`

Open: stated without proof.

> Suppose that a finite $p$-group $G$ has a subgroup of exponent $p$ and of index $p$. Must $G$
> also have a characteristic subgroup of exponent $p$ and of index bounded in terms of $p$?
>
> A subgroup has exponent $p$ if $x^p = 1$ for all its elements; this also allows the trivial
> subgroup, which does not change the question (a nontrivial $G$ has the nontrivial characteristic
> subgroup of central elements of order dividing $p$). The bound is a function $f$ of $p$ alone, the
> same for all such groups $G$.

```lean
theorem kourovka_17_118 :
    ∃ f : ℕ → ℕ, ∀ (p : ℕ), p.Prime → ∀ (G : Type) (_ : Group G), Finite G → IsPGroup p G →
      (∃ H : Subgroup G, H.index = p ∧ ∀ x ∈ H, x ^ p = 1) →
        ∃ K : Subgroup G, K.Characteristic ∧ (∀ x ∈ K, x ^ p = 1) ∧ K.index ≤ f p
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/17_118.lean, line 42](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/17_118.lean#L42).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/17_118.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/17_118.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
