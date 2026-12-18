---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture87.conjecture87
statement: formalized
---

# Written on the Wall II - Conjecture 87

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 11 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture87.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture87.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture87.conjecture87`

Solved: stated here without proof.

> WOWII [Conjecture 87](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$,
>
> $$b(G) \le 1 + \lambda_{\min}(G) + \Delta(\overline{G}),$$
>
> where $b(G)$ is the order of a largest induced bipartite subgraph, $\lambda_{\min}(G)$ is the
> smallest $\lambda(v)$, where $\lambda(v)$ is the independence number of the subgraph induced by the
> neighbours of $v$, and $\Delta(\overline{G})$ is the maximum degree of the complement. Equivalently,
> every vertex $v$ satisfies the bound with $\lambda(v)$ in place of $\lambda_{\min}(G)$.
>
> The claim is false. Take the vertices $0, \dots, 8$ and the edges $04, 05, 06, 07, 08, 14, 15, 16,
> 18, 25, 26, 27, 28, 35, 36, 37, 38, 47, 48$. Here $b = 8$, $\lambda_{\min} = 2$ and
> $\Delta(\overline{G}) = 4$, so the right side is $7$ at vertex $4$, where $\lambda(4) = 2$.

```lean
theorem conjecture87 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected →
      ∀ v, G.b ≤ 1 + indepNeighborsCard G v + Gᶜ.maxDegree
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture87.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture87.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture87.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture87.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
