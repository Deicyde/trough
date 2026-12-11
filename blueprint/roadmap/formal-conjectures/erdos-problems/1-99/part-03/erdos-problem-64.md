---
declaration: theorem
origin: cited
lean: Erdos64.erdos_64, Erdos64.erdos_64.variants.minDegree_ge_four_ediam_le_three_four_or_eight, Erdos64.erdos_64.variants.minDegree_ge_four_ediam_le_three
statement: formalized
---

# Erdős Problem 64

> *References:*
> - [erdosproblems.com/64](https://www.erdosproblems.com/64)
> - [Ca25] Carr, A., *Cycles of Length 4 or 8 in Graphs with Diameter 2 and Minimum Degree at Least
>   3*, [arXiv:2508.19302](https://arxiv.org/abs/2508.19302) (2025).
> - [Te26] Temeller, M. C., *Partial result on Erdős #64: graphs of diameter ≤ 3 and minimum degree
>   ≥ 4 contain a 4-cycle or an 8-cycle* (2026),
>   [GitHub](https://github.com/zey9310/zey9310-math/issues/1); proof claim 383 on
>   [erdosproblems.com/forum/thread/64/proof-claims](https://www.erdosproblems.com/forum/thread/64/proof-claims).

*Quoted from [FormalConjectures/ErdosProblems/64.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/64.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/64](https://www.erdosproblems.com/64).

The file states 3 research or textbook statements: 1 open and 2 solved.

## `Erdos64.erdos_64`

Open: stated without proof.

> Does every finite graph with minimum degree at least $3$
> contain a cycle of length $2^k$ for some $k \geq 2$?

```lean
theorem erdos_64 :
    ∀ (V : Type*) (G : SimpleGraph V) [Fintype V] [DecidableRel G.Adj],
        G.minDegree ≥ 3 → ∃ (k : ℕ) (v : V) (c : G.Walk v v),
            k ≥ 2 ∧ c.IsCycle ∧ c.length = 2^k
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/64.lean, line 42](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/64.lean#L42).

## `Erdos64.erdos_64.variants.minDegree_ge_four_ediam_le_three_four_or_eight`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000017](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000017).

> The case of minimum degree at least $4$ and diameter at most $3$, proved by Temeller [Te26]: such a
> graph contains a cycle of length $4$ or $8$. This extends Carr's theorem for diameter $2$ [Ca25].
> Diameter at most $3$ is written as `G.ediam ≤ 3`; a disconnected graph has infinite `ediam`, so the
> hypothesis includes connectivity.

```lean
theorem erdos_64.variants.minDegree_ge_four_ediam_le_three_four_or_eight :
    ∀ (V : Type*) (G : SimpleGraph V) [Fintype V] [DecidableRel G.Adj],
        G.minDegree ≥ 4 → G.ediam ≤ 3 → ∃ (v : V) (c : G.Walk v v),
            c.IsCycle ∧ (c.length = 4 ∨ c.length = 8)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/64.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/64.lean#L56).

## `Erdos64.erdos_64.variants.minDegree_ge_four_ediam_le_three`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000017](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000017).

> Consequently `erdos_64` holds for graphs of minimum degree at least $4$ and diameter at most $3$
> [Te26].

```lean
theorem erdos_64.variants.minDegree_ge_four_ediam_le_three :
    ∀ (V : Type*) (G : SimpleGraph V) [Fintype V] [DecidableRel G.Adj],
        G.minDegree ≥ 4 → G.ediam ≤ 3 → ∃ (k : ℕ) (v : V) (c : G.Walk v v),
            k ≥ 2 ∧ c.IsCycle ∧ c.length = 2^k
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/64.lean, line 68](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/64.lean#L68).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/64.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/64.lean)
- [erdosproblems.com/64](https://www.erdosproblems.com/64)
