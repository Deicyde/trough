---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture95.conjecture95
statement: formalized
---

# Written on the Wall II - Conjecture 95

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 13 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture95.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture95.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture95.conjecture95`

Solved: stated here without proof.

> WOWII [Conjecture 95](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$,
>
> $$\alpha(G) \le \left\lceil f(G) - \ln \mathrm{path}(G) \right\rceil,$$
>
> where $\alpha(G)$ is the independence number, $f(G)$ is the order of a largest induced forest, and
> $\mathrm{path}(G)$ is the order of a largest induced path.
>
> The claim is false. Take the vertices $0, \dots, 10$ and the edges $0\text{-}6$, $0\text{-}7$,
> $1\text{-}6$, $1\text{-}7$, $1\text{-}8$, $1\text{-}9$, $2\text{-}7$, $2\text{-}8$, $3\text{-}8$,
> $3\text{-}9$, $4\text{-}8$, $4\text{-}9$, $5\text{-}9$, $6\text{-}10$, $7\text{-}10$, $8\text{-}10$
> and $9\text{-}10$. Here $\alpha = 7$, $f = 8$ and $\mathrm{path} = 8$, so the right side is
> $\lceil 8 - \ln 8 \rceil = 6$.

```lean
theorem conjecture95 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected →
      (G.indepNum : ℤ) ≤ ⌈(G.largestInducedForestSize : ℝ) - Real.log G.path⌉
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture95.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture95.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture95.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture95.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
