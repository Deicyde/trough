---
declaration: theorem
origin: cited
lean: Erdos583.erdos_583, Erdos583.erdos_583.variants.regular, Erdos583.erdos_583.variants.connected_regular, Erdos583.erdos_583.variants.connected_bounded_ratio
statement: formalized
---

# Erdős Problem 583

> *References:*
> - [erdosproblems.com/583](https://www.erdosproblems.com/583)
> - [AnBa23] Anto, Nevil and Basavaraju, Manu, *Gallai's path decomposition for 2-degenerate graphs*.
>   Discrete Math. Theor. Comput. Sci. (2023), Paper No. 16, 11.
> - [BBB21] A. Blanché, M. Bonamy, and N. Bonichon, *Gallai's path decomposition in planar graphs*.
>   arXiv:2110.08870 (2021).
> - [BoPe19] Bonamy, Marthe and Perrett, Thomas J., *Gallai's path decomposition conjecture for graphs
>   of small maximum degree*. Discrete Math. (2019), 1293--1299.
> - [CFZ26] Chu, Yanan and Fan, Genghua and Zhou, Chuixiang, *Gallai's conjecture and the path number
>   of odd semi-cliques*. Discrete Math. (2026), Paper No. 114725, 6.
> - [Ch78] Chung, F. R. K., *On partitions of graphs into trees*. Discrete Math. (1978), 23-30.
> - [DeKo00] Dean, Nathaniel and Kouider, Mekkia, *Gallai's conjecture for disconnected graphs*.
>   Discrete Math. (2000), 43--54.
> - [Er71] Erdős, P., *Some unsolved problems in graph theory and combinatorial analysis*.
>   Combinatorial Mathematics and its Applications (Proc. Conf., Oxford, 1969) (1971), 97-109.
> - [Fa02] Fan, Genghua, *Subgraph coverings and edge switchings*. J. Combin. Theory Ser. B (2002),
>   54-83.
> - [Lo68] Lovász, L., *On covering of graphs*. Theory of Graphs (Proc. Colloq., Tihany, 1966) (1968),
>   231-236.
> - [Py96] Pyber, L., *Covering the edges of a connected graph by paths*. J. Combin. Theory Ser. B
>   (1996), 152-159.

*Quoted from [FormalConjectures/ErdosProblems/583.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/583.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/583](https://www.erdosproblems.com/583).

The file states 4 research or textbook statements: 1 open and 3 solved.

## `Erdos583.erdos_583`

Open: stated without proof.

> Every connected graph on $n$ vertices can be partitioned into at most $\lceil n/2\rceil$
> edge-disjoint paths.
>
> A problem of Erdős and Gallai.

```lean
theorem erdos_583 {V : Type*} [Fintype V] (G : SimpleGraph V) (hG : G.Connected) :
    ∃ D : Finset G.Subgraph,
      (∀ H ∈ D, IsPathSubgraph H) ∧
      IsDecomposition G D ∧
      D.card ≤ ⌈(Fintype.card V : ℚ) / 2⌉₊
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/583.lean, line 66](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/583.lean#L66).

## `Erdos583.erdos_583.variants.regular`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000070&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000070&version=1).

> Every finite $d$-regular simple graph on $n$ vertices with $d \ge 4$ (connected or disconnected)
> can be partitioned into $m$ edge-disjoint paths satisfying $3456 m \le 2303 n$, so
> $m \le \left(\frac{2}{3} - \frac{1}{3456}\right) n$. The restriction $d \ge 4$ excludes $d = 2$,
> where disjoint unions of triangles require $\frac{2}{3} n$ paths.

```lean
theorem erdos_583.variants.regular {V : Type*} [Fintype V] (G : SimpleGraph V)
    [DecidableRel G.Adj] {d : ℕ} (hd : 4 ≤ d) (hReg : G.IsRegularOfDegree d) :
    ∃ D : Finset G.Subgraph,
      (∀ H ∈ D, IsPathSubgraph H) ∧
      IsDecomposition G D ∧
      3456 * D.card ≤ 2303 * Fintype.card V
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/583.lean, line 81](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/583.lean#L81).

## `Erdos583.erdos_583.variants.connected_regular`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000070&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000070&version=1).

> Every connected finite $d$-regular simple graph on $n \ge 4$ vertices can be partitioned into $m$
> edge-disjoint paths satisfying $3456 m \le 2303 n$, for every degree $d$. The restriction
> $n \ge 4$ excludes $K_3$, which has $n = 3$ and requires $2 = \frac{2}{3} n$ paths.

```lean
theorem erdos_583.variants.connected_regular {V : Type*} [Fintype V] (G : SimpleGraph V)
    [DecidableRel G.Adj] {d : ℕ} (hG : G.Connected) (hn : 4 ≤ Fintype.card V)
    (hReg : G.IsRegularOfDegree d) :
    ∃ D : Finset G.Subgraph,
      (∀ H ∈ D, IsPathSubgraph H) ∧
      IsDecomposition G D ∧
      3456 * D.card ≤ 2303 * Fintype.card V
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/583.lean, line 96](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/583.lean#L96).

## `Erdos583.erdos_583.variants.connected_bounded_ratio`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000070&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000070&version=1).

> For every rational $K \ge 1$, every connected finite simple graph $G$ on $n \ge 4$ vertices
> whose maximum degree is at most $K$ times its average degree, that is,
> $\Delta(G) \cdot n \le 2 K |E(G)|$, can be partitioned into $m$ edge-disjoint paths
> satisfying $m \le \left(\frac{2}{3} - \frac{1}{120000 K^2}\right) n + 1$.

```lean
theorem erdos_583.variants.connected_bounded_ratio {V : Type*} [Fintype V] (G : SimpleGraph V)
    [DecidableRel G.Adj] {ratio : ℚ} (hRatio : 1 ≤ ratio) (hG : G.Connected)
    (hn : 4 ≤ Fintype.card V)
    (hDegRatio : (G.maxDegree : ℚ) * Fintype.card V ≤ ratio * (2 * G.edgeFinset.card)) :
    ∃ D : Finset G.Subgraph,
      (∀ H ∈ D, IsPathSubgraph H) ∧
      IsDecomposition G D ∧
      (D.card : ℚ) ≤ (2 / 3 - 1 / (120000 * ratio ^ 2)) * Fintype.card V + 1
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/583.lean, line 113](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/583.lean#L113).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/583.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/583.lean)
- [erdosproblems.com/583](https://www.erdosproblems.com/583)
