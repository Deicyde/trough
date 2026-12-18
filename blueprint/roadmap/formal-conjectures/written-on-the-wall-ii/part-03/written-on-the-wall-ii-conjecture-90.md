---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture90.conjecture90
statement: formalized
---

# Written on the Wall II - Conjecture 90

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 11 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture90.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture90.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture90.conjecture90`

Solved: stated here without proof.

> WOWII [Conjecture 90](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$ on $n$ vertices,
>
> $$b(G) \le \tfrac{1}{2} f(G) \left\lfloor 2^{\lambda_{\mathrm{avg}}(G)} \right\rfloor,$$
>
> where $b(G)$ is the order of a largest induced bipartite subgraph, $f(G)$ is the order of a largest
> induced forest, and $\lambda_{\mathrm{avg}}(G)$ is the average of $\lambda(v)$, where $\lambda(v)$
> is the independence number of the subgraph induced by the neighbours of $v$. The statement
> assumes $n \ge 2$, since for $K_1$ the right side is $1/2$.
>
> The claim is false. Take the vertices $0, \dots, 8$ and the edges $03, 04, 07, 08, 15, 16, 18, 25,
> 26, 34, 37, 38, 47, 48, 58, 78$. Here $b = 6$ and $f = 5$, while $\lambda_{\mathrm{avg}} = 14/9$, so
> $\lfloor 2^{14/9} \rfloor = 2$ and the right side is $5$.

```lean
theorem conjecture90 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] [Nontrivial α] (G : SimpleGraph α)
      [DecidableRel G.Adj], G.Connected →
      let lamAvg := (∑ v, (indepNeighborsCard G v : ℝ)) / Fintype.card α
      G.b ≤ G.largestInducedForestSize * ⌊(2 : ℝ) ^ lamAvg⌋ / 2
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture90.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture90.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture90.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture90.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
