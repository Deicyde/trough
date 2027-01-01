---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture55.conjecture55
statement: formalized
---

# Written on the Wall II - Conjecture 55

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 11 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture55.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture55.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture55.conjecture55`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000245&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000245&version=1).

> WOWII [Conjecture 55](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$,
>
> $$f(G) \ge \left\lceil \min_v \mathrm{even}(v) - 1 + \tfrac{1}{3} |N(A)| \right\rceil,$$
>
> where $f(G)$ is the order of a largest induced forest, $\mathrm{even}(v)$ is the number of vertices
> at even distance from $v$ (including $v$), $A$ is the set of vertices of minimum degree, and $N(A)$
> is the set of vertices adjacent to a vertex of $A$. The minimum is attained, so the claim says that
> some vertex $v$ satisfies the bound.
>
> The claim is false. Take the vertices $0, \dots, 7$ and the edges $03, 04, 05, 07, 13, 15, 16, 17,
> 24, 25, 26, 27, 34, 36, 46, 57$. This graph is $4$-regular, so $A$ and $N(A)$ are all $8$ vertices.
> Here $f = 4$ and the smallest $\mathrm{even}(v)$ is $4$, so the right side is
> $\lceil 17/3 \rceil = 6$. The graph is still a counterexample if $\mathrm{even}(v)$ does not count
> $v$ itself: then the right side is $\lceil 14/3 \rceil = 5$.
>
> The linked Lean proof uses a smaller counterexample, with $7$ vertices.

```lean
theorem conjecture55 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected →
      let A := Finset.univ.filter fun v => G.degree v = G.minDegree
      let NA := Finset.univ.filter fun v => ∃ u ∈ A, G.Adj u v
      ∃ v, (⌈(distEven G v : ℝ) - 1 + NA.card / 3⌉ : ℤ) ≤ G.largestInducedForestSize
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture55.lean, line 55](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture55.lean#L55).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture55.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture55.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
