---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture40.conjecture40, WrittenOnTheWallII.GraphConjecture40.conjecture40.variants.pathCoverNumber_le_one, WrittenOnTheWallII.GraphConjecture40.conjecture40.variants.isHamiltonian, WrittenOnTheWallII.GraphConjecture40.conjecture40.variants.isTree, WrittenOnTheWallII.GraphConjecture40.conjecture40.variants.unicyclic, WrittenOnTheWallII.GraphConjecture40.conjecture40.variants.bipartite_of_pathCover_le_diff, WrittenOnTheWallII.GraphConjecture40.conjecture40.variants.completeBipartite
statement: formalized
---

# Written on the Wall II - Conjecture 40

> *References:*
> - [DeLaVina] E. DeLaVina, [Written on the Wall II, Conjectures of
>   Graffiti.pc](http://cms.dt.uh.edu/faculty/delavinae/research/wowII/)
>   (current PDF:
>   [Conjecture 40](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=23)).
> - [Ch26] Y. Chen, *Formalized Results on Written on the Wall II, Erdős Problems 561 and 719,
>   Tree Hitting-Time Asymmetry, and OEIS A217785 in Lean 4*,
>   [yingchen066/lhd-extremal-graphs-lean](https://github.com/yingchen066/lhd-extremal-graphs-lean)
>   (2026), registered as
>   [PALOMAR-2026-12-04-000016](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000016).

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture40.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture40.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 7 research or textbook statements: 1 open and 6 solved.

## `WrittenOnTheWallII.GraphConjecture40.conjecture40`

Open: stated without proof.

> WOWII [Conjecture 40](http://cms.dt.uh.edu/faculty/delavinae/research/wowII/)
>
> For a nontrivial connected graph `G` the size `f(G)` of a largest induced forest
> satisfies `f(G) ≥ ceil((p(G) + b(G) + 1)/2)` where `p(G)` is the path cover
> number and `b(G)` is the largest induced bipartite subgraph size.

```lean
theorem conjecture40 (h_conn : G.Connected) (h_nontrivial : 1 < Fintype.card α) :
    ⌈(((pathCoverNumber G : ℝ) + b G + 1) / 2)⌉ ≤ G.largestInducedForestSize
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture40.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture40.lean#L53).

## `WrittenOnTheWallII.GraphConjecture40.conjecture40.variants.pathCoverNumber_le_one`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000016&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000016&version=1).

> WOWII Conjecture 40 holds for every nontrivial connected graph with path cover number at most $1$
> (i.e., every traceable graph), already noted in DeLaViña's March 6, 2004 comment [DeLaVina] and
> formalized in [Ch26].

```lean
theorem conjecture40.variants.pathCoverNumber_le_one (h_conn : G.Connected)
    (h_nontrivial : 1 < Fintype.card α) (hp : pathCoverNumber G ≤ 1) :
    ⌈(((pathCoverNumber G : ℝ) + b G + 1) / 2)⌉ ≤ G.largestInducedForestSize
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture40.lean, line 64](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture40.lean#L64).

## `WrittenOnTheWallII.GraphConjecture40.conjecture40.variants.isHamiltonian`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000016&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000016&version=1).

> WOWII Conjecture 40 holds unconditionally for every nontrivial Hamiltonian graph [Ch26].

```lean
theorem conjecture40.variants.isHamiltonian (h_ham : G.IsHamiltonian)
    (h_nontrivial : 1 < Fintype.card α) :
    ⌈(((pathCoverNumber G : ℝ) + b G + 1) / 2)⌉ ≤ G.largestInducedForestSize
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture40.lean, line 74](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture40.lean#L74).

## `WrittenOnTheWallII.GraphConjecture40.conjecture40.variants.isTree`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000016&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000016&version=1).

> WOWII Conjecture 40 holds unconditionally for every nontrivial finite tree [Ch26].

```lean
theorem conjecture40.variants.isTree (hT : G.IsTree)
    (h_nontrivial : 1 < Fintype.card α) :
    ⌈(((pathCoverNumber G : ℝ) + b G + 1) / 2)⌉ ≤ G.largestInducedForestSize
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture40.lean, line 84](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture40.lean#L84).

## `WrittenOnTheWallII.GraphConjecture40.conjecture40.variants.unicyclic`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000016&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000016&version=1).

> WOWII Conjecture 40 holds unconditionally for every nontrivial connected graph with at most
> $|V(G)|$ edges, covering all finite trees and all connected unicyclic graphs [Ch26].

```lean
theorem conjecture40.variants.unicyclic [DecidableRel G.Adj] (h_conn : G.Connected)
    (h_nontrivial : 1 < Fintype.card α) (hm : G.edgeFinset.card ≤ Fintype.card α) :
    ⌈(((pathCoverNumber G : ℝ) + b G + 1) / 2)⌉ ≤ G.largestInducedForestSize
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture40.lean, line 95](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture40.lean#L95).

## `WrittenOnTheWallII.GraphConjecture40.conjecture40.variants.bipartite_of_pathCover_le_diff`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000016&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000016&version=1).

> WOWII Conjecture 40 holds unconditionally for every nontrivial connected bipartite graph on
> bipartition $V = A \sqcup B$ ($|A| \le |B|$) satisfying $p(G) \le |B| - |A| + 1$ [Ch26].

```lean
theorem conjecture40.variants.bipartite_of_pathCover_le_diff (h_conn : G.Connected)
    (h_nontrivial : 1 < Fintype.card α) (A B : Finset α)
    (hdisj : Disjoint A B) (hcov : A ∪ B = Finset.univ)
    (hbip : G.IsBipartiteWith (A : Set α) (B : Set α))
    (hle : A.card ≤ B.card) (hp : pathCoverNumber G ≤ B.card - A.card + 1) :
    ⌈(((pathCoverNumber G : ℝ) + b G + 1) / 2)⌉ ≤ G.largestInducedForestSize
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture40.lean, line 106](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture40.lean#L106).

## `WrittenOnTheWallII.GraphConjecture40.conjecture40.variants.completeBipartite`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000016&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000016&version=1).

> WOWII Conjecture 40 holds unconditionally for all complete bipartite graphs $K_{m, n}$
> ($m, n \ge 1$) [Ch26].

```lean
theorem conjecture40.variants.completeBipartite
    {W₁ W₂ : Type*} [Fintype W₁] [Fintype W₂] [DecidableEq W₁] [DecidableEq W₂]
    [Nonempty W₁] [Nonempty W₂] :
    ⌈(((pathCoverNumber (completeBipartiteGraph W₁ W₂) : ℝ) +
        b (completeBipartiteGraph W₁ W₂) + 1) / 2)⌉ ≤
      (completeBipartiteGraph W₁ W₂).largestInducedForestSize
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture40.lean, line 122](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture40.lean#L122).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture40.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture40.lean)
- [Written on the Wall II, Conjectures of
  Graffiti.pc](http://cms.dt.uh.edu/faculty/delavinae/research/wowII/)
