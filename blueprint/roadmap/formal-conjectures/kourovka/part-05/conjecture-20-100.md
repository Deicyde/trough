---
declaration: theorem
origin: cited
lean: Kourovka.«20.100».kourovka_20_100
statement: formalized
---

# Conjecture 20.100

> by Z.-W. Sun
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 20.100.
>
> - [Su18] Z.-W. Sun, *On permutations of $\{1,\ldots,n\}$ and related topics*,
>   [arXiv:1811.10503](https://arxiv.org/abs/1811.10503) (2018).

*Quoted from [FormalConjectures/Kourovka/20_100.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/20_100.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«20.100».kourovka_20_100`

Open: stated without proof.

> Conjecture: Let $n$ be a positive integer, and let $G$ be a group containing no elements of
> order among $2,\ldots,n+1$. Then, for any $A\subseteq G$ with $|A|=n$, we may write
> $A=\{a_{1},\ldots,a_{n}\}$ with $a_{1},a_{2}^{2},\ldots,a_{n}^{n}$ pairwise distinct.
>
> An injective map $a$ from `Fin n` into $A$ with $|A| = n$ lists the elements of $A$; the index
> `i : Fin n` stands for $i + 1$. Elements of infinite order have `orderOf` equal to $0$, so they
> are allowed.
>
> The conjecture is known to hold for $n\leqslant 3$, and for torsion-free abelian groups [Su18].

```lean
theorem kourovka_20_100 :
    ∀ (G : Type) (_ : Group G) (n : ℕ), 0 < n →
      (∀ g : G, ¬ (2 ≤ orderOf g ∧ orderOf g ≤ n + 1)) →
      ∀ A : Finset G, A.card = n →
        ∃ a : Fin n → G, Function.Injective a ∧ (∀ i, a i ∈ A) ∧
          Function.Injective fun i => a i ^ (i.val + 1)
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/20_100.lean, line 47](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/20_100.lean#L47).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/20_100.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/20_100.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
