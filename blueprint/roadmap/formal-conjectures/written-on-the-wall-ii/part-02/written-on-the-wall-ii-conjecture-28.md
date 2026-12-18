---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture28.conjecture28
statement: formalized
---

# Written on the Wall II - Conjecture 28

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 11 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture28.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture28.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture28.conjecture28`

Solved: stated here without proof.

> WOWII [Conjecture 28](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$,
>
> $$b(G) \ge \mathrm{dist}_{\min}(A) + \mathrm{dist}_{\min}(M)^{1/4},$$
>
> where $b(G)$ is the order of a largest induced bipartite subgraph, $A$ and $M$ are the sets of
> vertices of minimum and maximum degree, and $\mathrm{dist}_{\min}(X)$ is the smallest distance
> between two distinct vertices of $X$ ($0$ if $X$ has fewer than two vertices).
>
> The claim is false. Take the vertices $0, \dots, 7$ and the edges $02, 04, 06, 07, 13, 15, 16, 17,
> 24, 26, 27, 35, 36, 37, 46, 57$. Here $b = 4$, $A = \{4, 5\}$ at distance $3$ and $M = \{6, 7\}$ at
> distance $2$, so the right side is $3 + 2^{1/4} > 4$.

```lean
theorem conjecture28 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected →
      let A := Finset.univ.filter fun v => G.degree v = G.minDegree
      let M := Finset.univ.filter fun v => G.degree v = G.maxDegree
      let dA := sInf {d | ∃ u ∈ A, ∃ v ∈ A, u ≠ v ∧ G.dist u v = d}
      let dM := sInf {d | ∃ u ∈ M, ∃ v ∈ M, u ≠ v ∧ G.dist u v = d}
      (dA : ℝ) + (dM : ℝ) ^ (1 / 4 : ℝ) ≤ G.b
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture28.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture28.lean#L49).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture28.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture28.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
