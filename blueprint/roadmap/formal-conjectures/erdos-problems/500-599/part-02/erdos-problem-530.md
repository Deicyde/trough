---
declaration: theorem
origin: cited
lean: Erdos530.erdos_530.parts.i, Erdos530.erdos_530.parts.ii, Erdos530.erdos_530.variants.alon_erdos
statement: formalized
---

# Erdős Problem 530

> *Reference:* [Erdős Problem 530](https://www.erdosproblems.com/530)

*Quoted from [FormalConjectures/ErdosProblems/530.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/530.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/530](https://www.erdosproblems.com/530).

The file states 3 research or textbook statements: 2 open and 1 solved.

## `Erdos530.erdos_530.parts.i`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-20-000144](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-20-000144).

> Let $\ell(N)$ be maximal such that every $N$-element finite set of reals contains a Sidon
> subset of cardinality $\ell(N)$. Komlós, Sulyok, and Szemerédi proved that
> $\ell(N) = \Theta(\sqrt N)$.

```lean
theorem erdos_530.parts.i :
    (fun N : ℕ => (ℓ N : ℝ)) =Θ[atTop] (fun N : ℕ => (N : ℝ).sqrt)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/530.lean, line 67](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/530.lean#L67).

## `Erdos530.erdos_530.parts.ii`

Open: stated without proof.

> Is $\ell(N) \sim \sqrt N$?

```lean
theorem erdos_530.parts.ii : (fun N : ℕ => (ℓ N : ℝ)) ~[atTop] (fun N : ℕ => (N : ℝ).sqrt)
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/530.lean, line 73](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/530.lean#L73).

## `Erdos530.erdos_530.variants.alon_erdos`

Open: stated without proof.

> Alon and Erdős asked whether every $N$-element finite set of reals can be written as the
> union of at most $(1 + o(1))\sqrt N$ Sidon sets.

```lean
theorem erdos_530.variants.alon_erdos : ∃ K : ℕ → ℕ,
    (∀ N, UniformSidonCoverBound N (K N)) ∧
    ∀ ε > 0, ∀ᶠ N in atTop, (K N : ℝ) ≤ (1 + ε) * (N : ℝ).sqrt
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/530.lean, line 79](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/530.lean#L79).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/530.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/530.lean)
- [erdosproblems.com/530](https://www.erdosproblems.com/530)
