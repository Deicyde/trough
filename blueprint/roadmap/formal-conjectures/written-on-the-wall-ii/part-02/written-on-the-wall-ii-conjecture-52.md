---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture52.conjecture52
statement: formalized
---

# Written on the Wall II - Conjecture 52

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 11 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture52.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture52.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture52.conjecture52`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000245&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000245&version=1).

> WOWII [Conjecture 52](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$ on $n$ vertices,
>
> $$f(G) \ge \left\lceil \left(\mathrm{dd}(G) + 1 + (n \bmod \Delta(G))\right) / 2 \right\rceil,$$
>
> where $f(G)$ is the order of a largest induced forest, $\mathrm{dd}(G)$ is the number of distinct
> degrees, and $\Delta(G)$ is the maximum degree.
>
> The statement assumes at least two vertices, since $\Delta(K_1) = 0$ and $n \bmod 0$ is undefined.
>
> The claim is false. Take the vertices $0, \dots, 8$ and the edges $02, 04, 06, 07, 08, 13, 15, 17,
> 18, 24, 26, 27, 28, 35, 38, 46, 47, 48, 67, 68, 78$. Here $f = 4$, there are $6$ distinct degrees,
> and $\Delta = 7$, so the right side is $\lceil 9/2 \rceil = 5$.

```lean
theorem conjecture52 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] [Nontrivial α] (G : SimpleGraph α)
      [DecidableRel G.Adj], G.Connected →
      let dd := (Finset.univ.image fun v => G.degree v).card
      (⌈((dd + 1 + Fintype.card α % G.maxDegree : ℕ) : ℝ) / 2⌉ : ℤ) ≤
        G.largestInducedForestSize
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture52.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture52.lean#L51).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture52.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture52.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
