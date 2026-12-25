---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture209.conjecture209
statement: formalized
---

# Written on the Wall II - Conjecture 209

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](http://cms.dt.uh.edu/faculty/delavinae/research/wowII/)
>
> Per the WOWII definitions, $\lambda(v)$ is the local independence number (the
> independence number of the subgraph induced on the neighbourhood of $v$, i.e.
> `indepNeighborsCard`), $\lambda_{\max}(G)$ is its maximum over all vertices,
> and the *frequency* of $\lambda_{\max}(G)$ is the number of vertices attaining
> the maximum. Note that the original statement reads $|E(\bar G)|$ — the edge
> count of the **complement** (rendered with an overline that is easy to miss in
> plain-text copies of the list).
>
> ## Counterexample
>
> For every $m \geq 7$, take a clique $K_m$ with a distinguished vertex $s$; add
> two nonadjacent vertices, each adjacent to all of the clique except $s$; and
> add two pendant vertices adjacent exactly to $s$. The resulting connected
> graph on $m + 4$ vertices has $\lambda_{\max} = 3$ attained exactly at the $m$
> clique vertices, and $|E(\bar G)| = 2m + 6$, so the premise
> $(1/6)(1 + 2|E(\bar G)|) \leq \operatorname{freq}(\lambda_{\max})$ becomes
> $4m + 13 \leq 6m$, which holds for all $m \geq 7$. Both pendant vertices must
> be endpoints of any Hamiltonian path, yet both attach to the same vertex $s$,
> so no Hamiltonian path exists.
>
> The smallest member ($m = 7$) has 11 vertices and graph6 encoding
> `J?o}]^Nr}^_`; an exhaustive search over all 1,018,690,325 connected graphs
> on $4 \leq n \leq 11$ vertices (graphs on at most 3 vertices are trivially
> traceable) shows it is the unique counterexample of minimum order.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture209.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/WrittenOnTheWallII/GraphConjecture209.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture209.conjecture209`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000082&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000082&version=1).

> WOWII [Conjecture 209](http://cms.dt.uh.edu/faculty/delavinae/research/wowII/)
>
> If $G$ is a simple connected graph with $n > 1$ such that
> $\frac{1}{6}\left(1 + 2\,|E(\bar G)|\right) \leq$ frequency of
> $\lambda_{\max}(G)$, then $G$ has a Hamiltonian path. Here $\bar G$ is the
> complement of $G$, $\lambda_{\max}(G)$ is the maximum over all vertices of the
> independence number of the neighbourhood, and the frequency is the number of
> vertices attaining that maximum.
>
> This conjecture is false. The counterexample family in the module docstring
> satisfies the premise and has no Hamiltonian path.

```lean
theorem conjecture209 : ¬
    ∀ (α : Type) [Fintype α] [DecidableEq α] [Nontrivial α]
      (G : SimpleGraph α) [DecidableRel G.Adj] (_h : G.Connected),
      (1 : ℝ) / 6 * (1 + 2 * ((Gᶜ).edgeFinset.card : ℝ)) ≤ lambdaMaxFreq G →
      ∃ a b : α, ∃ p : G.Walk a b, p.IsHamiltonian
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture209.lean, line 87](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/WrittenOnTheWallII/GraphConjecture209.lean#L87).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture209.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/WrittenOnTheWallII/GraphConjecture209.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](http://cms.dt.uh.edu/faculty/delavinae/research/wowII/)
