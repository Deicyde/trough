---
declaration: theorem
origin: cited
lean: Erdos111.erdos_111, Erdos111.erdos_111.variants.lower_bound, Erdos111.erdos_111.variants.upper_bound_existence, Erdos111.erdos_111.variants.erdos_conjecture, Erdos111.erdos_111.variants.one_add_eps
statement: formalized
---

# Erdős Problem 111

> *References:*
> - [erdosproblems.com/111](https://www.erdosproblems.com/111)
> - [Er81] Erdős, P., On the combinatorial problems which I would most like to see solved. (1981)
> - [EHS82] Erdős, P., Hajnal, A., and Szemerédi, E., On almost bipartite large chromatic graphs.
>   Theory and practice of combinatorics (1982), 117–123.
> - [Er87] Erdős, P., Some problems on finite and infinite graphs. (1987)
> - [Er90] Erdős, P., Some of my favourite unsolved problems. (1990)
> - [Er97d] Erdős, P., Some recent problems and results in graph theory. (1997)
> - [Er97f] Erdős, P., Some unsolved problems. (1997)
> - [Pl26] Plasma AI, Lean proof that $h_G(n)/n \to \infty$ for every graph that is not
>   countably colourable. [plasma-ai/erdos-111](https://github.com/plasma-ai/erdos-111) (2026).
>
> See also Erdős Problem [74].
>
> ## Formalization notes
>
> - **`bipartiteDistance G`**: the minimum number of edges to delete from a (finite) simple graph $G$
>   to make it bipartite. Defined as the infimum over all spanning subgraphs $H \leq G$ with
>   `H.IsBipartite` of the number of edges in `G.edgeSet \ H.edgeSet`.
>
> - **`hG G n`**: for a graph $G$ on vertex type $V$, `hG G n` is the supremum over all sets $S$ of
>   vertices of cardinality $n$ of `bipartiteDistance (G.induce S)`. This matches the problem's
>   formulation: "any subgraph of $G$ on $n$ vertices can be made bipartite after deleting at most
>   $h_G(n)$ edges."

*Quoted from [FormalConjectures/ErdosProblems/111.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/111.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/111](https://www.erdosproblems.com/111).

The file states 5 research or textbook statements: 1 open and 4 solved.

## `Erdos111.erdos_111`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-10-19-000007](https://palomar-registry.org/entry.html?id=PALOMAR-2026-10-19-000007).

> **Erdős Problem 111** (Erdős, Hajnal, Szemerédi [EHS82]):
>
> If $G$ is a graph with chromatic number $\aleph_1$, is it true that $h_G(n)/n \to \infty$?
>
> Formally: for every graph $G$ (on a type $V$) with chromatic cardinal $\aleph_1$, the ratio
> $h_G(n)/n$ tends to infinity: for every constant $C$, all sufficiently large $n$ satisfy
> $h_G(n) > C \cdot n$.
>
> The answer is yes [Pl26]: if every finite subgraph on $m$ vertices can be made bipartite by
> deleting at most $Cm$ edges, then $G$ is countably colourable.

```lean
theorem erdos_111 :
    ∀ (V : Type) (G : SimpleGraph V), G.chromaticCardinal = ℵ_ 1 →
      Filter.Tendsto (fun n : ℕ => (hG G n : ℝ) / n) Filter.atTop Filter.atTop
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/111.lean, line 89](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/111.lean#L89).

## `Erdos111.erdos_111.variants.lower_bound`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-10-19-000007](https://palomar-registry.org/entry.html?id=PALOMAR-2026-10-19-000007).

> **Linear lower bound (ZFC, [EHS82])**: Every graph $G$ with chromatic number $\aleph_1$ has
> $h_G(n) \geq c \cdot n$ for some positive constant $c > 0$ and all sufficiently large $n$
> (i.e., the *linear* lower bound $h_G(n) \gg n$ is known).
>
> This follows from the fact that every graph with uncountable chromatic number contains
> $\aleph_1$ vertex-disjoint odd cycles of some fixed odd length $\ell$: any induced subgraph
> on $n$ vertices containing $\gg n / \ell$ such cycles requires removing $\gg n$ edges to
> become bipartite.
>
> This is a *strictly weaker* statement than the headline `erdos_111`, which asks for
> $h_G(n)/n \to \infty$ (i.e., $h_G(n)$ grows *super-linearly* — the constant `c` could be
> taken arbitrarily large for a fixed graph $G$). The super-linear bound was proved in [Pl26].

```lean
theorem erdos_111.variants.lower_bound :
    ∀ (V : Type) (G : SimpleGraph V), G.chromaticCardinal = ℵ_ 1 →
      ∃ c : ℝ, 0 < c ∧
        ∀ᶠ n : ℕ in Filter.atTop, c * n ≤ hG G n
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/111.lean, line 112](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/111.lean#L112).

## `Erdos111.erdos_111.variants.upper_bound_existence`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000058](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000058).

> **Upper bound existence (Erdős-Hajnal-Szemerédi [EHS82])**: There exists a graph $G$ with
> chromatic number $\aleph_1$ such that $h_G(n) \ll n^{3/2}$, i.e., there is a constant $C > 0$
> with $h_G(n) \leq C \cdot n^{3/2}$ for all $n$.

```lean
theorem erdos_111.variants.upper_bound_existence :
    ∃ (V : Type) (G : SimpleGraph V), G.chromaticCardinal = ℵ_ 1 ∧
      (fun n : ℕ => (hG G n : ℝ)) =O[atTop] (fun n : ℕ => (n : ℝ) ^ (3 / 2 : ℝ))
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/111.lean, line 125](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/111.lean#L125).

## `Erdos111.erdos_111.variants.erdos_conjecture`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000058](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000058).

> Erdős conjectured [Er81] that for every $\varepsilon > 0$ there is a graph $G$ with
> $\chi(G) = \aleph_1$ such that $h_G(n) \ll n^{1+\varepsilon}$.
> The graph is chosen after $\varepsilon$.
>
> Proved in ZFC by Tanner Clary, with AI assistance, by establishing
> $h_{\mathrm{Sh}_k(L)}(n) \le (2k - 1) n^{1 + 1/k}$ for every linear order $L$ and $k \ge 1$ via a
> weighted inductive 2-coloring, and constructing a tree-of-colorings graph over $\mathrm{Sh}_k$ of
> chromatic cardinal $\aleph_1$ that embeds injectively as a subgraph of $\mathrm{Sh}_k(\widetilde{L})$.

```lean
theorem erdos_111.variants.erdos_conjecture :
    ∀ ε : ℝ, 0 < ε → ∃ (V : Type) (G : SimpleGraph V),
      G.chromaticCardinal = ℵ_ 1 ∧
        (fun n : ℕ => (hG G n : ℝ)) =O[atTop] (fun n : ℕ => (n : ℝ) ^ (1 + ε))
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/111.lean, line 142](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/111.lean#L142).

## `Erdos111.erdos_111.variants.one_add_eps`

Open: stated without proof.

> A stronger variant asks for a single graph that works for every $\varepsilon>0$.
> The Erdős conjecture `erdos_111.variants.erdos_conjecture` allows the graph to depend on
> $\varepsilon$; its solution does not settle this variant.

```lean
theorem erdos_111.variants.one_add_eps :
    ∃ (V : Type) (G : SimpleGraph V), G.chromaticCardinal = ℵ_ 1 ∧
      ∀ ε : ℝ, 0 < ε →
        (fun n : ℕ => (G.maxSubgraphEdgeDistToBipartite n : ℝ)) =O[atTop]
          (fun n : ℕ => (n : ℝ) ^ (1 + ε))
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/111.lean, line 152](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/111.lean#L152).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/111.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/111.lean)
- [erdosproblems.com/111](https://www.erdosproblems.com/111)
