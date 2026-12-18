---
declaration: theorem
origin: cited
lean: BollobasEldridgeCatlinConjecture.bollobas_eldridge_catlin_conjecture, BollobasEldridgeCatlinConjecture.bollobas_eldridge_catlin_conjecture.variants.sauer_spencer, BollobasEldridgeCatlinConjecture.bollobas_eldridge_catlin_conjecture.variants.maxDegree_le_two, BollobasEldridgeCatlinConjecture.bollobas_eldridge_catlin_conjecture.variants.maxDegree_three_large_n, BollobasEldridgeCatlinConjecture.bollobas_eldridge_catlin_conjecture.variants.edgeless
statement: formalized
---

# The Bollobás–Eldridge–Catlin conjecture on graph packing (1978)

> *References:*
> * [BE78] Bollobás, B. and Eldridge, S. E. (1978). "Packings of graphs and applications to
>   computational complexity." *J. Combin. Theory Ser. B* 25, pp. 105--124.
> * [Ca74] Catlin, P. A. (1974). "Subgraphs of graphs, I." *Discrete Math.* 10, pp. 225--233.
> * [SS78] Sauer, N. and Spencer, J. (1978). "Edge disjoint placement of graphs."
>   *J. Combin. Theory Ser. B* 25, pp. 295--302.
> * [AF93] Aigner, M. and Brandt, S. (1993). "Embedding arbitrary graphs of maximum degree two."
>   *J. London Math. Soc.* 48, pp. 39--51.
> * [CSS03] Csaba, B., Shokoufandeh, A. and Szemerédi, E. (2003). "Proof of a conjecture of
>   Bollobás and Eldridge for graphs of maximum degree three." *Combinatorica* 23, pp. 35--72.
>
> For sufficiently large $n$, [Lin and Yang](https://arxiv.org/abs/2612.05794) and
> [Kim and Liu](https://arxiv.org/abs/2612.10346) prove the conjecture when one maximum degree
> has a fixed upper bound. Kim and Liu also prove packing for arbitrary maximum degrees when
> $(\Delta_1+1)(\Delta_2+1) \le (1-\varepsilon)n$ for fixed $0 < \varepsilon < 1$ and sufficiently
> large $n$ (Theorems 1.2 and 1.3).

*Quoted from [FormalConjectures/Paper/BollobasEldridgeCatlinConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Paper/BollobasEldridgeCatlinConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 5 research or textbook statements: 1 open and 4 solved. It also has 2 API statements, counted here but not shown.

## `BollobasEldridgeCatlinConjecture.bollobas_eldridge_catlin_conjecture`

Open: stated without proof.

> **The Bollobás–Eldridge–Catlin conjecture (1978).**
>
> If $G_1$ and $G_2$ are graphs on the same $n$ vertices with maximum degrees $\Delta_1$,
> $\Delta_2$ satisfying $(\Delta_1 + 1)(\Delta_2 + 1) \le n + 1$, then $G_1$ and $G_2$ pack.

```lean
theorem bollobas_eldridge_catlin_conjecture :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G₁ G₂ : SimpleGraph V)
      [DecidableRel G₁.Adj] [DecidableRel G₂.Adj],
      (G₁.maxDegree + 1) * (G₂.maxDegree + 1) ≤ Fintype.card V + 1 → Packs G₁ G₂
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Paper/BollobasEldridgeCatlinConjecture.lean, line 62](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Paper/BollobasEldridgeCatlinConjecture.lean#L62).

## `BollobasEldridgeCatlinConjecture.bollobas_eldridge_catlin_conjecture.variants.sauer_spencer`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-14-000010](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-14-000010).

> **The Sauer–Spencer theorem (1978).**
>
> If $2\Delta_1\Delta_2 < n$ then $G_1$ and $G_2$ pack.
>
> *Reference:* [SS78].

```lean
theorem bollobas_eldridge_catlin_conjecture.variants.sauer_spencer
    {V : Type} [Fintype V] [DecidableEq V] (G₁ G₂ : SimpleGraph V)
    [DecidableRel G₁.Adj] [DecidableRel G₂.Adj]
    (h : 2 * G₁.maxDegree * G₂.maxDegree < Fintype.card V) : Packs G₁ G₂
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Paper/BollobasEldridgeCatlinConjecture.lean, line 77](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Paper/BollobasEldridgeCatlinConjecture.lean#L77).

## `BollobasEldridgeCatlinConjecture.bollobas_eldridge_catlin_conjecture.variants.maxDegree_le_two`

Solved: stated here without proof.

> **Maximum degree two (Aigner–Brandt 1993).**
>
> The conjecture holds whenever one of the graphs has maximum degree at most $2$.
>
> *Reference:* [AF93].

```lean
theorem bollobas_eldridge_catlin_conjecture.variants.maxDegree_le_two
    {V : Type} [Fintype V] [DecidableEq V] (G₁ G₂ : SimpleGraph V)
    [DecidableRel G₁.Adj] [DecidableRel G₂.Adj] (hΔ : G₁.maxDegree ≤ 2)
    (h : (G₁.maxDegree + 1) * (G₂.maxDegree + 1) ≤ Fintype.card V + 1) : Packs G₁ G₂
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Paper/BollobasEldridgeCatlinConjecture.lean, line 91](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Paper/BollobasEldridgeCatlinConjecture.lean#L91).

## `BollobasEldridgeCatlinConjecture.bollobas_eldridge_catlin_conjecture.variants.maxDegree_three_large_n`

Solved: stated here without proof.

> **Maximum degree three, for large $n$ (Csaba–Shokoufandeh–Szemerédi 2003).**
>
> There is an $n_0$ such that the conjecture holds for all graphs on $n \ge n_0$ vertices when
> one of them has maximum degree at most $3$.
>
> *Reference:* [CSS03].

```lean
theorem bollobas_eldridge_catlin_conjecture.variants.maxDegree_three_large_n :
    ∃ n₀ : ℕ, ∀ {V : Type} [Fintype V] [DecidableEq V] (G₁ G₂ : SimpleGraph V)
      [DecidableRel G₁.Adj] [DecidableRel G₂.Adj], n₀ ≤ Fintype.card V → G₁.maxDegree ≤ 3 →
      (G₁.maxDegree + 1) * (G₂.maxDegree + 1) ≤ Fintype.card V + 1 → Packs G₁ G₂
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Paper/BollobasEldridgeCatlinConjecture.lean, line 107](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Paper/BollobasEldridgeCatlinConjecture.lean#L107).

## `BollobasEldridgeCatlinConjecture.bollobas_eldridge_catlin_conjecture.variants.edgeless`

Proved here.

> **The case where one graph has no edges.**
>
> If $\Delta_2 = 0$ then $G_2$ is edgeless and the conjecture holds trivially.

```lean
theorem bollobas_eldridge_catlin_conjecture.variants.edgeless
    {V : Type} [Fintype V] [DecidableEq V] (G₁ G₂ : SimpleGraph V)
    [DecidableRel G₁.Adj] [DecidableRel G₂.Adj] (h : G₂.maxDegree = 0) : Packs G₁ G₂
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Paper/BollobasEldridgeCatlinConjecture.lean, line 131](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Paper/BollobasEldridgeCatlinConjecture.lean#L131).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/BollobasEldridgeCatlinConjecture.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Paper/BollobasEldridgeCatlinConjecture.lean)
- [Lin and Yang](https://arxiv.org/abs/2612.05794)
