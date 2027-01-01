---
declaration: theorem
origin: cited
lean: Arxiv.«2612.38967».rainbow_threshold
statement: formalized
---

# Rainbow independent sets under a maximum degree bound

> Xinmin Hou and Tongchang Miao,
> *Rainbow Independent Sets in Cycles and Graphs of Maximum Degree Two*.
>
> *References:*
> - [arXiv:2612.38967v1, Problem 3.1](https://arxiv.org/pdf/2612.38967v1#page=8)

*Quoted from [FormalConjectures/Arxiv/2612.38967/RainbowThreshold.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2612.38967/RainbowThreshold.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2612.38967».rainbow_threshold`

Open: stated without proof.

> Problem 3.1. For integers $k \ge 3$ and $1 \le m \le n$, determine the least number of
> colours $r$ such that in every finite simple graph of maximum degree at most $k$, every
> indexed family of $r$ independent sets of size $n$ has a rainbow independent set of size $m$.
> The sets may repeat. The $m$ vertices must be distinct and come from distinct indices.

```lean
theorem rainbow_threshold :
    ∀ k n m : ℕ, 3 ≤ k → 1 ≤ m → m ≤ n →
      IsLeast {r : ℕ | ∀ (v : ℕ) (G : SimpleGraph (Fin v)),
        (∀ x, (G.neighborSet x).ncard ≤ k) →
        ∀ I : Fin r → Finset (Fin v), (∀ i, (I i).card = n ∧ G.IsIndepSet (I i)) →
        ∃ (c : Fin m ↪ Fin r) (f : Fin m ↪ Fin v), (∀ i, f i ∈ I (c i)) ∧
          G.IsIndepSet (Set.range f)}
        (rainbow_threshold.answer k n m)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2612.38967/RainbowThreshold.lean, line 45](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2612.38967/RainbowThreshold.lean#L45).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2612.38967/RainbowThreshold.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2612.38967/RainbowThreshold.lean)
- [arXiv:2612.38967v1, Problem 3.1](https://arxiv.org/pdf/2612.38967v1#page=8)
