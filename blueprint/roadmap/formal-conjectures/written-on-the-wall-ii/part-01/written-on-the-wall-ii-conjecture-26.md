---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture26.conjecture26
statement: formalized
---

# Written on the Wall II - Conjecture 26

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 13 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture26.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture26.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture26.conjecture26`

Solved: stated here without proof.

> WOWII [Conjecture 26](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$,
>
> $$b(G) \ge \left\lceil 1 + \mathrm{dd}(G)^{1/4} \right\rceil,$$
>
> where $b(G)$ is the order of a largest induced bipartite subgraph and $\mathrm{dd}(G)$ is the number
> of distinct vertex degrees. The statement assumes two vertices, since $K_1$ gives $1 \ge 2$.
>
> The claim is false. Take two cliques, on $A = \{0, \dots, 81\}$ and on $\{82, \dots, 162\}$, and
> join $i \in A$ to $82 + j$ exactly when $j < i$. The vertex $i \in A$ has degree $81 + i$ and the
> vertex $82 + j$ has degree $161 - j$, so $\mathrm{dd} = 82$ and the right side is
> $\lceil 1 + 82^{1/4} \rceil = 5$. An induced bipartite subgraph has at most two vertices in each
> clique, so $b = 4$.

```lean
theorem conjecture26 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] [Nontrivial α]
      (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected →
      ⌈1 + ((Finset.univ.image fun v => G.degree v).card : ℝ) ^ (1 / 4 : ℝ)⌉ ≤
        (G.largestInducedBipartiteSubgraphSize : ℤ)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture26.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture26.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture26.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture26.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
