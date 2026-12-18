---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture62.conjecture62
statement: formalized
---

# Written on the Wall II - Conjecture 62

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 11 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture62.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture62.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture62.conjecture62`

Solved: stated here without proof.

> WOWII [Conjecture 62](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$,
>
> $$f(G) \ge \gamma(G) + \lambda_{\max}(G) - 1,$$
>
> where $f(G)$ is the order of a largest induced forest, $\gamma(G)$ is the domination number, and
> $\lambda_{\max}(G)$ is the largest $\lambda(v)$, where $\lambda(v)$ is the independence number of
> the subgraph induced by the neighbours of $v$.
>
> The claim is false. Take the vertices $0, \dots, 8$ and the edges $03, 04, 06, 07, 15, 16, 17, 18,
> 25, 26, 27, 28, 34, 36, 38, 47, 48$. Here $f = 5$, $\gamma = 3$ and $\lambda_{\max} = 4$, so the
> right side is $6$.

```lean
theorem conjecture62 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected →
      (G.dominationNumber + Finset.univ.sup (fun v => indepNeighborsCard G v) : ℤ) - 1 ≤
        G.largestInducedForestSize
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture62.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture62.lean#L49).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture62.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture62.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
