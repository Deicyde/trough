---
declaration: theorem
origin: cited
lean: Erdos701.erdos_701
statement: formalized
---

# Erdős Problem 701

> *References:*
> - [erdosproblems.com/701](https://www.erdosproblems.com/701)
> - [CLL26] Chang, F., Liu, H. and Liu, M., *A proof of Chvátal's conjecture via a sharp
>   correlation inequality*. [arXiv:2609.19123](https://arxiv.org/abs/2609.19123) (2026).

*Quoted from [FormalConjectures/ErdosProblems/701.lean](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/ErdosProblems/701.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [9eff2f0c](https://github.com/google-deepmind/formal-conjectures/tree/9eff2f0c9a99a20a3509096edee655025c1c44f1), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/701](https://www.erdosproblems.com/701).

The file states 1 research or textbook statement: 1 solved.

## `Erdos701.erdos_701`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-09-17-000004](https://palomar-registry.org/entry.html?id=PALOMAR-2026-09-17-000004).

> Let $\mathcal{F}$ be a family of sets closed under taking subsets (i.e. if
> $B\subseteq A\in\mathcal{F}$ then $B\in \mathcal{F}$). There exists some element $x$ such that
> whenever $\mathcal{F}'\subseteq \mathcal{F}$ is an intersecting subfamily we have
>
> $$\lvert \mathcal{F}'\rvert \leq \lvert \{ A\in \mathcal{F} : x\in A\}\rvert.$$
>
> Chang, Liu and Liu proved this [CLL26].

```lean
theorem erdos_701 : ∀ {X : Type} [Nonempty X] [Fintype X],
    ∀ (F : Set (Set X)), IsLowerSet F →
      ∃ x : X, ∀ᵉ (F' ⊆ F),
        F'.Intersecting →
          (#F' ≤ #{ A : Set X | A ∈ F ∧ x ∈ A })
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/701.lean, line 45](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/ErdosProblems/701.lean#L45).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/701.lean at 9eff2f0c](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/ErdosProblems/701.lean)
- [erdosproblems.com/701](https://www.erdosproblems.com/701)
