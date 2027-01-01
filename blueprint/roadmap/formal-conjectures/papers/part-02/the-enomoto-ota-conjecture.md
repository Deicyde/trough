---
declaration: theorem
origin: cited
lean: EnomotoOtaConjecture.enomoto_ota_conjecture, EnomotoOtaConjecture.enomoto_ota_conjecture.variants.large_n, EnomotoOtaConjecture.enomoto_ota_conjecture.variants.k_eq_one
statement: formalized
---

# The Enomoto–Ota conjecture

> *References:*
> - [EnOt00] H. Enomoto and K. Ota, *Partitions of a graph into paths with prescribed endvertices
>   and lengths*, J. Graph Theory **34** (2000), no. 2, 163–169.
>   [doi:10.1002/1097-0118(200006)34:2<163::AID-JGT5>3.0.CO;2-K](https://doi.org/10.1002/1097-0118(200006)34:2<163::AID-JGT5>3.0.CO;2-K)
> - [CHMS14] V. Coll, A. Halperin, C. Magnant, and P. Salehi Nowbandegani,
>   *Enomoto and Ota's conjecture holds for large graphs*, Graphs Combin. **34** (2018), no. 6,
>   1619–1635; arXiv:1408.0408 (2014).
>   [doi:10.1007/s00373-018-1956-y](https://doi.org/10.1007/s00373-018-1956-y),
>   [arXiv:1408.0408](https://arxiv.org/abs/1408.0408)
> - [Or60] O. Ore, *Note on Hamilton circuits*, Amer. Math. Monthly **67** (1960), 55.

*Quoted from [FormalConjectures/Paper/EnomotoOtaConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/EnomotoOtaConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 1 open and 2 solved. It also has 2 test statements and 2 API statements, counted here but not shown.

## `EnomotoOtaConjecture.enomoto_ota_conjecture`

Open: stated without proof.

> **The Enomoto–Ota conjecture (2000).**
>
> Let $G$ be a finite simple graph on $n$ vertices satisfying $\sigma_2(G) \ge n + k - 1$ for an
> integer $k \ge 1$. Then for any $k$ distinct vertices $v_1, \dots, v_k$ of $G$ and any positive
> integers $m_1, \dots, m_k$ with $\sum_{i=1}^k m_i = n$, there exists a partition of $V(G)$ into
> $k$ vertex-disjoint paths $P_1, \dots, P_k$ such that each $P_i$ has $m_i$ vertices and has $v_i$
> as an endvertex.
>
> *Reference:* [EnOt00].

```lean
theorem enomoto_ota_conjecture :
    ∀ {V : Type} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj]
      (k : ℕ), 1 ≤ k →
      ∀ (v : Fin k → V), Function.Injective v →
      ∀ (m : Fin k → ℕ) (hm : ∀ i, 0 < m i),
        (∑ i, m i = Fintype.card V) →
        OreDegreeCondition G (Fintype.card V + k - 1) →
        ∃ p : (i : Fin k) → Fin (m i) → V,
          IsEndvertexPathPartition G v m hm p
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Paper/EnomotoOtaConjecture.lean, line 77](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/EnomotoOtaConjecture.lean#L77).

## `EnomotoOtaConjecture.enomoto_ota_conjecture.variants.large_n`

Solved: stated here without proof.

> **Asymptotic resolution (Coll–Halperin–Magnant–Salehi Nowbandegani, 2014):** For every fixed
> $k \ge 1$, the Enomoto–Ota conjecture holds for all sufficiently large graphs.
>
> *Reference:* [CHMS14].

```lean
theorem enomoto_ota_conjecture.variants.large_n :
    ∀ k : ℕ, 1 ≤ k →
      ∀ᶠ n : ℕ in atTop,
        ∀ (G : SimpleGraph (Fin n)) [DecidableRel G.Adj]
          (v : Fin k → Fin n), Function.Injective v →
        ∀ (m : Fin k → ℕ) (hm : ∀ i, 0 < m i),
          (∑ i, m i = n) →
          OreDegreeCondition G (n + k - 1) →
          ∃ p : (i : Fin k) → Fin (m i) → Fin n,
            IsEndvertexPathPartition G v m hm p
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Paper/EnomotoOtaConjecture.lean, line 95](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/EnomotoOtaConjecture.lean#L95).

## `EnomotoOtaConjecture.enomoto_ota_conjecture.variants.k_eq_one`

Solved: stated here without proof.

> **The $k = 1$ case (Ore 1960):** Every graph on $n \ge 1$ vertices with $\sigma_2(G) \ge n$
> admits a Hamiltonian path starting at any prescribed vertex.
>
> *Reference:* [Or60].

```lean
theorem enomoto_ota_conjecture.variants.k_eq_one :
    ∀ {V : Type} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj]
      (v : Fin 1 → V) (m : Fin 1 → ℕ) (hm : ∀ i, 0 < m i),
      (∑ i, m i = Fintype.card V) →
      OreDegreeCondition G (Fintype.card V) →
      ∃ p : (i : Fin 1) → Fin (m i) → V,
        IsEndvertexPathPartition G v m hm p
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Paper/EnomotoOtaConjecture.lean, line 114](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/EnomotoOtaConjecture.lean#L114).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/EnomotoOtaConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/EnomotoOtaConjecture.lean)
- [doi:10.1002/1097-0118(200006)34:2<163::AID-JGT5>3.0.CO;2-K](https://doi.org/10.1002/1097-0118%28200006%2934:2%3C163::AID-JGT5%3E3.0.CO;2-K)
