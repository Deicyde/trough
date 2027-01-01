---
declaration: theorem
origin: cited
lean: Kourovka.«20.99».kourovka_20_99
statement: formalized
---

# Conjecture 20.99

> by Z.-W. Sun
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 20.99.
>
> - [Zh08] W.-J. Zhu, *On Sun's conjecture concerning disjoint cosets*, Int. J. Mod. Math., 3
>   (2008), 197–206, [arXiv:0807.2207](https://arxiv.org/abs/0807.2207).

*Quoted from [FormalConjectures/Kourovka/20_99.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/20_99.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«20.99».kourovka_20_99`

Open: stated without proof.

> Conjecture: Let $a_{1}G_{1},\ldots,a_{k}G_{k}$, $k>1$, be finitely many pairwise disjoint left
> cosets in a group $G$ with $[G:G_{i}]\lt \infty$ for all $i=1,\ldots,k$. Then
> $\gcd([G:G_{i}],[G:G_{j}])\geqslant k$ for some $1\leqslant i\lt j\leqslant k$.
>
> The conjecture is known to hold for $k=2,3,4$; the cases $k=3,4$ are proved in [Zh08].
> A comment of 2026 in the Notebook mentions an unverified AI manuscript that claims the cases
> $k=5,6$.

```lean
theorem kourovka_20_99 :
    ∀ (G : Type) (_ : Group G) (k : ℕ), 1 < k → ∀ (H : Fin k → Subgroup G) (a : Fin k → G),
      (∀ i, (H i).FiniteIndex) →
      (Pairwise fun i j => Disjoint (a i • (H i : Set G)) (a j • (H j : Set G))) →
        ∃ i j, i < j ∧ k ≤ Nat.gcd (H i).index (H j).index
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/20_99.lean, line 47](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/20_99.lean#L47).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/20_99.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/20_99.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
