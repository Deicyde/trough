---
declaration: theorem
origin: cited
lean: ChudnovskySeymourSullivan.chudnovsky_seymour_sullivan, ChudnovskySeymourSullivan.chudnovsky_seymour_sullivan.variants.le_gamma, ChudnovskySeymourSullivan.chudnovsky_seymour_sullivan.variants.dunkum_hamburger_por, ChudnovskySeymourSullivan.chudnovsky_seymour_sullivan.variants.chen_karson_liu_shen, ChudnovskySeymourSullivan.chudnovsky_seymour_sullivan.variants.two_cliques, ChudnovskySeymourSullivan.chudnovsky_seymour_sullivan.variants.sullivan, ChudnovskySeymourSullivan.chudnovsky_seymour_sullivan.variants.liang_xu, ChudnovskySeymourSullivan.chudnovsky_seymour_sullivan.variants.fox_keevash_sudakov
statement: formalized
---

# The Chudnovsky–Seymour–Sullivan conjecture

> For a digraph $G$, let $\beta(G)$ be the least number of arcs whose deletion leaves $G$ acyclic,
> and $\gamma(G)$ the number of unordered pairs of distinct vertices joined by no arc. A digraph is
> $m$-free if it has no directed cycle of length at most $m$. Chudnovsky, Seymour and Sullivan
> proved $\beta(G) \le \gamma(G)$ for every $3$-free digraph and conjectured
> $\beta(G) \le \gamma(G)/2$ [CSS08]. The directed $4$-cycle shows that the constant $1/2$ cannot
> be lowered.
>
> The conjecture is open [CHL26]. Known general bounds include $\beta(G) \le 0.88\,\gamma(G)$
> [DHP11] and $\beta(G) \le 0.8616\,\gamma(G)$ [CKLS15]. It holds when the vertex set is the
> union of two cliques and for circular interval digraphs [CSS08]. For $m$-free digraphs Sullivan
> conjectured $\beta(G) \le 2\gamma(G)/((m+1)(m-2))$ [LX13, Conjecture 1.3]; Liang and Xu proved
> $\beta(G) \le \gamma(G)/(m-2)$ for $m \ge 4$ [LX13], and Fox, Keevash and Sudakov proved
> $\beta(G) \le c\,\gamma(G)/r^2$ when every directed cycle has length at least $r \ge 4$ [FKS10].
>
> As in [CSS08], digraphs have no parallel arcs, which matches `Digraph V`.
>
> *References:*
> * [Open Problem Garden](https://www.openproblemgarden.org/op/non_edges_vs_feedback_edge_sets_in_digraphs)
> * [CSS08] Chudnovsky, M., Seymour, P., Sullivan, B. (2008). "Cycles in dense digraphs."
>   *Combinatorica* 28, pp. 1--18.
> * [FKS10] Fox, J., Keevash, P., Sudakov, B. (2010). "Directed graphs without short cycles."
>   *Combin. Probab. Comput.* 19, pp. 285--301. [arXiv:0809.4690](https://arxiv.org/abs/0809.4690)
> * [DHP11] Dunkum, M., Hamburger, P., Pór, A. (2011). "Destroying cycles in digraphs."
>   *Combinatorica* 31, pp. 55--66.
> * [LX13] Liang, H., Xu, J.-M. (2013). "Minimum feedback arc set of m-free digraphs."
>   *Inform. Process. Lett.* 113, pp. 260--264. [arXiv:1204.4516](https://arxiv.org/abs/1204.4516)
> * [CKLS15] Chen, K., Karson, S., Liu, D., Shen, J. (2015). "On the Chudnovsky–Seymour–Sullivan
>   conjecture on cycles in triangle-free digraphs." *Electron. J. Linear Algebra* 28.
>   [arXiv:0909.2468](https://arxiv.org/abs/0909.2468)
> * [CHL26] Chen, B., Hou, J., Liu, S. (2026). "Feedback edge set in bipartite digraph."
>   [arXiv:2609.06462](https://arxiv.org/abs/2609.06462)

*Quoted from [FormalConjectures/Other/ChudnovskySeymourSullivan.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/ChudnovskySeymourSullivan.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 8 research or textbook statements: 2 open and 6 solved. It also has 2 API statements, counted here but not shown.

## `ChudnovskySeymourSullivan.chudnovsky_seymour_sullivan`

Open: stated without proof.

> **The Chudnovsky–Seymour–Sullivan conjecture.** If $G$ is $3$-free, then
> $\beta(G) \le \gamma(G)/2$ [CSS08].

```lean
theorem chudnovsky_seymour_sullivan :
    ∀ {V : Type} [Fintype V] (G : Digraph V), IsThreeFree G →
      ∃ F : Finset (V × V), 2 * F.card ≤ nonEdgeCount G ∧ IsAcyclic (deleteArcs G F)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/ChudnovskySeymourSullivan.lean, line 102](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/ChudnovskySeymourSullivan.lean#L102).

## `ChudnovskySeymourSullivan.chudnovsky_seymour_sullivan.variants.le_gamma`

Solved: stated here without proof.

> If $G$ is $3$-free, then $\beta(G) \le \gamma(G)$ [CSS08, 1.1].

```lean
theorem chudnovsky_seymour_sullivan.variants.le_gamma {V : Type} [Fintype V] (G : Digraph V)
    (hG : IsThreeFree G) :
    ∃ F : Finset (V × V), F.card ≤ nonEdgeCount G ∧ IsAcyclic (deleteArcs G F)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/ChudnovskySeymourSullivan.lean, line 109](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/ChudnovskySeymourSullivan.lean#L109).

## `ChudnovskySeymourSullivan.chudnovsky_seymour_sullivan.variants.dunkum_hamburger_por`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000170](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000170).

> If $G$ is $3$-free, then $\beta(G) \le 0.88\,\gamma(G)$ [DHP11].

```lean
theorem chudnovsky_seymour_sullivan.variants.dunkum_hamburger_por {V : Type} [Fintype V]
    (G : Digraph V) (hG : IsThreeFree G) :
    ∃ F : Finset (V × V), (F.card : ℝ) ≤ 0.88 * nonEdgeCount G ∧
      IsAcyclic (deleteArcs G F)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/ChudnovskySeymourSullivan.lean, line 117](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/ChudnovskySeymourSullivan.lean#L117).

## `ChudnovskySeymourSullivan.chudnovsky_seymour_sullivan.variants.chen_karson_liu_shen`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000170](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000170).

> If $G$ is $3$-free, then $\beta(G) \le 0.8616\,\gamma(G)$ [CKLS15].

```lean
theorem chudnovsky_seymour_sullivan.variants.chen_karson_liu_shen {V : Type} [Fintype V]
    (G : Digraph V) (hG : IsThreeFree G) :
    ∃ F : Finset (V × V), (F.card : ℝ) ≤ 0.8616 * nonEdgeCount G ∧
      IsAcyclic (deleteArcs G F)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/ChudnovskySeymourSullivan.lean, line 126](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/ChudnovskySeymourSullivan.lean#L126).

## `ChudnovskySeymourSullivan.chudnovsky_seymour_sullivan.variants.two_cliques`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000070](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000070).

> The conjecture holds when the vertex set is the union of two sets $M$ and $M^c$ in which every
> two distinct vertices are joined by an arc [CSS08, 3.1].

```lean
theorem chudnovsky_seymour_sullivan.variants.two_cliques {V : Type} [Fintype V] (G : Digraph V)
    (hG : IsThreeFree G) (M : Set V) (hM : ∀ u ∈ M, ∀ v ∈ M, u ≠ v → G.Adj u v ∨ G.Adj v u)
    (hMc : ∀ u ∉ M, ∀ v ∉ M, u ≠ v → G.Adj u v ∨ G.Adj v u) :
    ∃ F : Finset (V × V), 2 * F.card ≤ nonEdgeCount G ∧ IsAcyclic (deleteArcs G F)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/ChudnovskySeymourSullivan.lean, line 136](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/ChudnovskySeymourSullivan.lean#L136).

## `ChudnovskySeymourSullivan.chudnovsky_seymour_sullivan.variants.sullivan`

Open: stated without proof.

> **Sullivan's conjecture.** If $G$ is $m$-free with $m \ge 3$, then
> $\beta(G) \le 2\gamma(G)/((m+1)(m-2))$ [LX13, Conjecture 1.3]. Here $m = k + 3$; the case $k = 0$
> is `chudnovsky_seymour_sullivan`.

```lean
theorem chudnovsky_seymour_sullivan.variants.sullivan :
    ∀ {V : Type} [Fintype V] (G : Digraph V) (k : ℕ), IsFree G (k + 3) →
      ∃ F : Finset (V × V), (k + 4) * (k + 1) * F.card ≤ 2 * nonEdgeCount G ∧
        IsAcyclic (deleteArcs G F)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/ChudnovskySeymourSullivan.lean, line 146](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/ChudnovskySeymourSullivan.lean#L146).

## `ChudnovskySeymourSullivan.chudnovsky_seymour_sullivan.variants.liang_xu`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000171](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000171).

> If $G$ is $m$-free with $m \ge 4$, then $\beta(G) \le \gamma(G)/(m-2)$ [LX13, Theorem 1.4].
> Here $m = k + 4$.

```lean
theorem chudnovsky_seymour_sullivan.variants.liang_xu {V : Type} [Fintype V] (G : Digraph V)
    (k : ℕ) (hG : IsFree G (k + 4)) :
    ∃ F : Finset (V × V), (k + 2) * F.card ≤ nonEdgeCount G ∧ IsAcyclic (deleteArcs G F)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/ChudnovskySeymourSullivan.lean, line 156](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/ChudnovskySeymourSullivan.lean#L156).

## `ChudnovskySeymourSullivan.chudnovsky_seymour_sullivan.variants.fox_keevash_sudakov`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000038](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000038).

> There is a constant $c$ such that $\beta(G) \le c\,\gamma(G)/r^2$ whenever every directed cycle
> of $G$ has length at least $r \ge 4$ [FKS10].

```lean
theorem chudnovsky_seymour_sullivan.variants.fox_keevash_sudakov :
    ∃ c : ℝ, 0 < c ∧ ∀ {V : Type} [Fintype V] (G : Digraph V) (r : ℕ), 4 ≤ r →
      IsFree G (r - 1) → ∃ F : Finset (V × V),
        (F.card : ℝ) ≤ c * nonEdgeCount G / r ^ 2 ∧ IsAcyclic (deleteArcs G F)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/ChudnovskySeymourSullivan.lean, line 165](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/ChudnovskySeymourSullivan.lean#L165).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Other/ChudnovskySeymourSullivan.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/ChudnovskySeymourSullivan.lean)
- [Open Problem Garden](https://www.openproblemgarden.org/op/non_edges_vs_feedback_edge_sets_in_digraphs)
