---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture70.conjecture70
statement: formalized
---

# Written on the Wall II - Conjecture 70

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 13 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture70.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture70.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture70.conjecture70`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000245&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000245&version=1).

> WOWII [Conjecture 70](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$,
>
> $$\mathrm{tree}(G) \ge \left\lfloor \mathrm{dist}_{\mathrm{avg}}(C, V) \right\rfloor + \lambda_{\max}(G),$$
>
> where $\mathrm{tree}(G)$ is the order of a largest induced tree, $C$ is the center,
> $\mathrm{dist}_{\mathrm{avg}}(C, V)$ is the average of the positive distances from a vertex of $C$ to a
> vertex, and $\lambda_{\max}(G)$ is the largest independence number of the subgraph induced by the
> neighbours of a vertex. The maximum is attained, so the claim says that every vertex $v$ satisfies
> the bound with $\lambda(v)$ in place of $\lambda_{\max}(G)$.
>
> The claim is false. Take the vertices $0, \dots, 10$ and the edges $0\text{-}7$, $0\text{-}9$,
> $1\text{-}8$, $2\text{-}8$, $3\text{-}9$, $4\text{-}9$, $5\text{-}9$, $6\text{-}9$ and $i\text{-}10$ for
> $1 \le i \le 6$. Here $\mathrm{tree} = 7$, $C = \{3, 4, 5, 6\}$, $\mathrm{dist}_{\mathrm{avg}}(C, V) = 2$ and
> $\lambda(10) = 6$, so the right side is $8$.

```lean
theorem conjecture70 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected →
      let C := Finset.univ.filter fun v => v ∈ G.center
      let PC := (C ×ˢ Finset.univ).filter fun p => 0 < G.dist p.1 p.2
      let avgC := (∑ p ∈ PC, (G.dist p.1 p.2 : ℝ)) / PC.card
      ∀ v, ⌊avgC⌋ + indepNeighborsCard G v ≤ (G.largestInducedTreeSize : ℤ)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture70.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture70.lean#L53).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture70.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture70.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
