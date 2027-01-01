---
declaration: theorem
origin: cited
lean: Mathoverflow363834.mathoverflow_363834
statement: formalized
---

# Mathoverflow 363834: Circular arrangements with distinct adjacent sums

> Zhi-Wei Sun conjectured that every subset with more than two elements of an additive abelian
> group of odd order can be arranged in a circle so that the sums of adjacent elements are
> pairwise distinct.
>
> *References:*
> - [mathoverflow/363834](https://mathoverflow.net/questions/363834).
> - Asked by [*Zhi-Wei Sun*](https://mathoverflow.net/users/124654/zhi-wei-sun).
> - Zhi-Wei Sun, *Some new problems in additive combinatorics*,
>   [arXiv:1309.1679](https://arxiv.org/abs/1309.1679), Conjecture 3.3 (i).

*Quoted from [FormalConjectures/Mathoverflow/363834.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/363834.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow363834.mathoverflow_363834`

Open: stated without proof.

> Let $G$ be an additive abelian group of odd order and $A\subseteq G$ with $|A|=n>2$.
> There is an enumeration $a_0,\ldots,a_{n-1}$ of $A$ such that the adjacent sums
> $a_i+a_{i+1}$, including the sum of the last and first elements, are pairwise distinct.

```lean
theorem mathoverflow_363834 :
    ∀ (G : Type) [AddCommGroup G] [Finite G], Odd (Nat.card G) →
      ∀ A : Finset G, 2 < A.card →
        ∃ a : Fin A.card → G, Function.Injective a ∧ (∀ i, a i ∈ A) ∧
          Function.Injective (fun i => a i + a (finRotate A.card i))
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Mathoverflow/363834.lean, line 43](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/363834.lean#L43).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/363834.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/363834.lean)
- [mathoverflow/363834](https://mathoverflow.net/questions/363834)
