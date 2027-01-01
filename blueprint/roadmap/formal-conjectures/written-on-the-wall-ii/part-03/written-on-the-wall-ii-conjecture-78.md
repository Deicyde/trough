---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture78.conjecture78
statement: formalized
---

# Written on the Wall II - Conjecture 78

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 13 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture78.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture78.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture78.conjecture78`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000245&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000245&version=1).

> WOWII [Conjecture 78](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$,
>
> $$\mathrm{tree}(G) \ge \left\lceil \frac{\mathrm{path}(G)}{3} + \lambda_{\max}(G) - 1 \right\rceil,$$
>
> where $\mathrm{tree}(G)$ is the order of a largest induced tree, $\mathrm{path}(G)$ is the order of a
> largest induced path, and $\lambda_{\max}(G)$ is the largest independence number of the subgraph
> induced by the neighbours of a vertex. The maximum is attained, so the claim says that every
> vertex $v$ satisfies the bound with $\lambda(v)$ in place of $\lambda_{\max}(G)$.
>
> The claim is false. Take the vertices $0, \dots, 9$ and the edges $06, 07, 09, 16, 18,
> 19, 27, 29, 38, 39, 49, 59, 69, 79$. Here $\mathrm{tree} = 7$, $\mathrm{path} = 7$ and
> $\lambda(9) = 6$, so the right side is $\lceil 22/3 \rceil = 8$.

```lean
theorem conjecture78 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected →
      ∀ v, (⌈(path G : ℝ) / 3 + indepNeighborsCard G v - 1⌉ : ℤ) ≤ G.largestInducedTreeSize
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture78.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture78.lean#L51).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture78.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture78.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
