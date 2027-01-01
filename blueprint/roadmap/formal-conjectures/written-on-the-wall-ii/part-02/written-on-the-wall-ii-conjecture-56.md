---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture56.conjecture56
statement: formalized
---

# Written on the Wall II - Conjecture 56

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 13 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture56.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture56.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture56.conjecture56`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000245&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000245&version=1).

> WOWII [Conjecture 56](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$,
>
> $$f(G) \ge \left\lceil \sqrt{\mathrm{dist}_{\max}(A) \, \bigl(1 + \deg_{\mathrm{avg}}(\overline{G})\bigr)}
> \right\rceil,$$
>
> where $f(G)$ is the order of a largest induced forest, $A$ is the set of vertices of minimum
> degree, $\mathrm{dist}_{\max}(A)$ is the largest distance between two vertices of $A$, and
> $\deg_{\mathrm{avg}}(\overline{G})$ is the average degree of the complement.
>
> The claim is false. Take the vertices $0, \dots, 9$ and the edges $02, 04, 06, 08, 09,
> 13, 15, 17, 19, 24, 26, 28, 35, 37, 39, 46, 48, 57, 59, 68, 79$. Here $f = 4$,
> $A = \{1, \dots, 8\}$, $\mathrm{dist}_{\max}(A) = 3$ and $\deg_{\mathrm{avg}}(\overline{G}) = 24/5$, so
> the right side is $\lceil \sqrt{87/5} \rceil = 5$.

```lean
theorem conjecture56 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected →
      let A := {v | G.degree v = G.minDegree}
      let avgc := (∑ v, (Gᶜ.degree v : ℝ)) / Fintype.card α
      (⌈Real.sqrt (distMaxSet G A * (1 + avgc))⌉ : ℤ) ≤ G.largestInducedForestSize
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture56.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture56.lean#L52).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture56.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture56.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
