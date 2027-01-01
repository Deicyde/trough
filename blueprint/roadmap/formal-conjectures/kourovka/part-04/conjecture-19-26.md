---
declaration: theorem
origin: cited
lean: Kourovka.«19.26».kourovka_19_26
statement: formalized
---

# Conjecture 19.26

> by W. Dicks
>
> *References:*
> - [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 19.26.
> - [Ni26] Nilradical, *Cosets among products with two representations*,
>   [result page](https://nilradical.ai/results/kourovka-19-26/)
>   and [Lean proof](https://github.com/alunik/kourovka-lean/blob/7aadd605c7b65bc4c4adf8860caf630a09271a82/Kourovka/Problem1926/Hamidoune.lean) (2026).

*Quoted from [FormalConjectures/Kourovka/19_26.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/19_26.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `Kourovka.«19.26».kourovka_19_26`

Solved: stated here without proof.

> (Y. O. Hamidoune). Suppose that $A$ and $B$ are finite subsets of a group $G$ such that
> $|A|\geqslant 2$ and $|B|\geqslant 2$, and let $A\cdot_{2}B$ denote the set of elements of $G$ which
> can be expressed in the form $ab$ for at least two different $(a,b)\in A\times B$. Is it true that
> $|A|+|B|-(1/2)|AB|-(1/2)|A\cdot_{2}B|\leqslant\max\{2,|gH|\,:\,H\leqslant G,\;g\in G,\;gH\subseteq
> A\cdot_{2}B\}$?
>
> This is proved if $G$ is abelian. The maximum is at least the left-hand side exactly when the
> left-hand side is at most $2$ or at most $|H|=|gH|$ for some coset $gH\subseteq A\cdot_2B$.
>
> The answer is affirmative: [Ni26] proves the inequality for arbitrary groups, with a proof
> formalized in Lean.

```lean
theorem kourovka_19_26 :
    ∀ (G : Type) (_ : Group G) (_ : DecidableEq G) (A B : Finset G), 2 ≤ A.card → 2 ≤ B.card →
      let A2B := (A * B).filter fun g => 2 ≤ ((A ×ˢ B).filter fun q => q.1 * q.2 = g).card
      let L : ℝ := A.card + B.card - (A * B).card / 2 - A2B.card / 2
      L ≤ 2 ∨ ∃ (H : Subgroup G) (g : G), g • (H : Set G) ⊆ A2B ∧ L ≤ Nat.card H
```

Category `research solved`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/19_26.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/19_26.lean#L52).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/19_26.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/19_26.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
