---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture248.conjecture248
statement: formalized
---

# Written on the Wall II - Conjecture 248

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 11 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture248.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/WrittenOnTheWallII/GraphConjecture248.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture248.conjecture248`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000122](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000122).

> WOWII [Conjecture 248](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$ with $\mathrm{girth}(G) \ge 6$,
>
> $$\gamma_t(G) \ge \sqrt{2 p(G)},$$
>
> where $\gamma_t(G)$ is the total domination number and $p(G)$ is the path covering number (the
> minimum number of vertex-disjoint paths that cover all vertices). Here $\mathrm{girth}(G)$ is the
> length of a shortest cycle, and `SimpleGraph.girth` is $0$ for an acyclic graph, so trees are
> excluded.
>
> The claim is false. Let $G$ be the $6$-cycle with $10$ pendant vertices attached to one cycle
> vertex $v$, so $n = 16$ and $\mathrm{girth}(G) = 6$. Then
> $\gamma_t(G) = 4$. Only one path of a cover passes through $v$, and it contains at most two
> pendant vertices, so $p(G) \ge 9$ and $\sqrt{2 p(G)} \ge \sqrt{18} > 4$.

```lean
theorem conjecture248 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α),
      G.Connected → 6 ≤ G.girth →
      √(2 * (G.pathCoverNumber : ℝ)) ≤ G.totalDominationNumber
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture248.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/WrittenOnTheWallII/GraphConjecture248.lean#L52).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture248.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/WrittenOnTheWallII/GraphConjecture248.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
