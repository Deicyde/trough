---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture105.conjecture105
statement: formalized
---

# Written on the Wall II - Conjecture 105

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 13 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture105.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture105.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture105.conjecture105`

Solved: stated here without proof.

> WOWII [Conjecture 105](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$,
>
> $$\alpha(G) \le \mathrm{tree}(G) \sqrt{\gamma(G)} - 1,$$
>
> where $\alpha(G)$ is the independence number, $\mathrm{tree}(G)$ is the order of a largest induced
> tree, and $\gamma(G)$ is the domination number. The statement assumes two vertices, since $K_1$
> gives $1 \le 0$.
>
> The claim is false. Take the vertices $0, \dots, 17$ and the edges $0\text{-}1$, $0\text{-}2$,
> $0\text{-}3$, $0\text{-}4$, $0\text{-}5$, $0\text{-}6$, $0\text{-}12$, $0\text{-}13$, $0\text{-}14$,
> $0\text{-}15$, $0\text{-}16$, $0\text{-}17$, $1\text{-}7$, $1\text{-}8$, $1\text{-}9$,
> $1\text{-}10$, $1\text{-}11$, $1\text{-}12$, $1\text{-}13$, $1\text{-}14$, $1\text{-}15$,
> $1\text{-}16$ and $1\text{-}17$. This is two adjacent vertices $0, 1$ with five leaves each and six
> common neighbours. Here $\alpha = 16$, $\mathrm{tree} = 12$ and $\gamma = 2$, so the right side is
> $12 \sqrt{2} - 1 < 16$.

```lean
theorem conjecture105 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] [Nontrivial α]
      (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected →
      (G.indepNum : ℝ) ≤ G.largestInducedTreeSize * Real.sqrt G.dominationNumber - 1
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture105.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture105.lean#L53).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture105.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture105.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
