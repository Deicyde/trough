---
declaration: theorem
origin: cited
lean: Erdos14.erdos_14.parts.i, Erdos14.erdos_14.parts.ii
statement: formalized
---

# Erdős Problem 14

> *References:*
> - [erdosproblems.com/14](https://www.erdosproblems.com/14)
> - [KK26] Liam Kruer and Jensen Kohlmeyer, *A uniform square-root lower bound for non-unique sums
>   and a resolution of Erdős problem 14*, preprint, September 2026
>   ([PDF](https://liamkruer.com/assets/work/conjectures/problems/erdos-14/paper/proof.pdf)).

*Quoted from [FormalConjectures/ErdosProblems/14.lean](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/ErdosProblems/14.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [9eff2f0c](https://github.com/google-deepmind/formal-conjectures/tree/9eff2f0c9a99a20a3509096edee655025c1c44f1), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/14](https://www.erdosproblems.com/14).

The file states 2 research or textbook statements: 2 solved.

## `Erdos14.erdos_14.parts.i`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000033](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000033).

> Let $A ⊆ \mathbb{N}$. Let $B ⊆ \mathbb{N}$ be the set of integers which are representable
> in exactly one way as the sum of two elements from $A$. Is it true that for all
> $\epsilon > 0$ and large $N$, $|\{1,\ldots,N\} \setminus B| \gg_\epsilon N^{1/2 - \epsilon}$?
>
> The answer is yes: Kruer and Kohlmeyer [KK26] proved the stronger uniform lower bound
> $|\{1,\ldots,N\} \setminus B| \gg N^{1/2}$ for every $A \subseteq \mathbb{N}$.

```lean
theorem erdos_14.parts.i :
    ∀ A, ∀ ε > 0, nonUniqueSumCount A ≫ almostSquareRoot ε
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/14.lean, line 62](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/ErdosProblems/14.lean#L62).

## `Erdos14.erdos_14.parts.ii`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000033](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000033).

> Is it possible that $|\{1,\ldots,N\} \setminus B| = o(N^\frac{1}{2})$?
>
> The answer is no: Kruer and Kohlmeyer [KK26] proved $|\{1,\ldots,N\} \setminus B| \gg N^{1/2}$
> for every $A \subseteq \mathbb{N}$.

```lean
theorem erdos_14.parts.ii :
    ¬ ∃ (A : Set ℕ), IsLittleO atTop (nonUniqueSumCount A) squareRoot
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/14.lean, line 74](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/ErdosProblems/14.lean#L74).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/14.lean at 9eff2f0c](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/ErdosProblems/14.lean)
- [erdosproblems.com/14](https://www.erdosproblems.com/14)
