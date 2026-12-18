---
declaration: theorem
origin: cited
lean: Erdos585.erdos_585, Erdos585.erdos_585.variants.isTheta, Erdos585.erdos_585.variants.lower_bound, Erdos585.erdos_585.variants.upper_bound
statement: formalized
---

# Erdős Problem 585

> *References:*
> - [erdosproblems.com/585](https://www.erdosproblems.com/585)
> - [CJMM24] Chakraborti, D. and Janzer, O. and Methuku, A. and Montgomery, R., _Edge-disjoint
>   cycles with the same vertex set_. [arXiv:2404.07190](https://arxiv.org/abs/2404.07190) (2024).
> - [Er76b] Erdős, P., _Problems and results in graph theory and combinatorial analysis_.
>   Proceedings of the Fifth British Combinatorial Conference (Univ. Aberdeen, Aberdeen, 1975)
>   (1976), 169-192.
> - [PRS95] Pyber, L. and Rödl, V. and Szemerédi, E., _Dense graphs without 3-regular subgraphs_.
>   Journal of Combinatorial Theory, Series B 63 (1995), 41-54.

*Quoted from [FormalConjectures/ErdosProblems/585.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/585.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/585](https://www.erdosproblems.com/585).

The file states 4 research or textbook statements: 2 open and 2 solved. It also has 1 test statement, counted here but not shown.

## `Erdos585.erdos_585`

Open: stated without proof.

> What is the maximum number of edges that a graph on $n$ vertices can have if it does not contain
> two edge-disjoint cycles with the same vertex set?

```lean
theorem erdos_585 : ∀ n, maxEdges n = erdos_585.answer n
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/585.lean, line 64](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/585.lean#L64).

## `Erdos585.erdos_585.variants.isTheta`

Open: stated without proof.

> What is the maximum number of edges that a graph on $n$ vertices can have if it does not contain
> two edge-disjoint cycles with the same vertex set? Here the question asks for the order of growth.

```lean
theorem erdos_585.variants.isTheta :
    (fun n ↦ (maxEdges n : ℝ)) =Θ[atTop] erdos_585.variants.isTheta.answer
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/585.lean, line 74](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/585.lean#L74).

## `Erdos585.erdos_585.variants.lower_bound`

Solved: stated here without proof.

> Pyber, Rödl, and Szemerédi [PRS95] constructed such a graph with $\gg n\log\log n$ edges.
>
> Their graphs have no $4$-regular subgraph, and two edge-disjoint cycles with the same vertex set
> form a $4$-regular graph [CJMM24].

```lean
theorem erdos_585.variants.lower_bound :
    ∃ c : ℝ, 0 < c ∧ ∀ᶠ n : ℕ in atTop, ∃ G : SimpleGraph (Fin n),
      ¬ HasTwoEdgeDisjointCyclesSameVertexSet G ∧
      c * (n : ℝ) * Real.log (Real.log n) ≤ G.edgeSet.ncard
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/585.lean, line 85](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/585.lean#L85).

## `Erdos585.erdos_585.variants.upper_bound`

Solved: stated here without proof.

> Chakraborti, Janzer, Methuku, and Montgomery [CJMM24] have shown that such a graph can have at
> most $n(\log n)^{O(1)}$ many edges. Indeed, they prove that there exists a constant $C>0$ such
> that for any $k\geq 2$ there is a $c_k$ such that if a graph has $n$ vertices and at least
> $c_kn(\log n)^{C}$ many edges then it contains $k$ pairwise edge-disjoint cycles with the same
> vertex set.
>
> This is the case $k = 2$ of [CJMM24, Theorem 2], with $t = C$ and $c = c_2$.

```lean
theorem erdos_585.variants.upper_bound :
    ∃ t c : ℝ, 0 < c ∧ ∀ᶠ n : ℕ in atTop, ∀ G : SimpleGraph (Fin n),
      c * (n : ℝ) * (Real.log n) ^ t ≤ G.edgeSet.ncard →
      HasTwoEdgeDisjointCyclesSameVertexSet G
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/585.lean, line 101](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/585.lean#L101).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/585.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/585.lean)
- [erdosproblems.com/585](https://www.erdosproblems.com/585)
