---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture73.conjecture73
statement: formalized
---

# Written on the Wall II - Conjecture 73

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 13 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture73.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture73.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture73.conjecture73`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000245&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000245&version=1).

> WOWII [Conjecture 73](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$,
>
> $$\mathrm{tree}(G) \ge \left\lfloor \tfrac{1}{2} \, \mathrm{ecc}_{\mathrm{avg}}(G) \right\rfloor + \lambda_{\max}(G),$$
>
> where $\mathrm{tree}(G)$ is the order of a largest induced tree, $\mathrm{ecc}_{\mathrm{avg}}(G)$ is the
> average eccentricity, and $\lambda_{\max}(G)$ is the largest independence number of the subgraph
> induced by the neighbours of a vertex. The maximum is attained, so the claim says that every vertex
> $v$ satisfies the bound with $\lambda(v)$ in place of $\lambda_{\max}(G)$.
>
> The claim is false. Take the vertices $0, \dots, 10$ and the edges $0\text{-}8$, $1\text{-}8$,
> $2\text{-}8$, $3\text{-}8$, $4\text{-}9$, $5\text{-}9$, $6\text{-}9$, $7\text{-}9$ and $i\text{-}10$ for
> $i \in \{0, 1, 2, 4, 5, 6\}$. Here $\mathrm{tree} = 7$, $\mathrm{ecc}_{\mathrm{avg}} = 49/11$ and
> $\lambda(10) = 6$, so the right side is $\lfloor 49/22 \rfloor + 6 = 8$.

```lean
theorem conjecture73 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected →
      let avgecc := (∑ v, ((G.eccent v).toNat : ℝ)) / Fintype.card α
      ∀ v, ⌊avgecc / 2⌋ + indepNeighborsCard G v ≤ (G.largestInducedTreeSize : ℤ)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture73.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture73.lean#L52).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture73.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture73.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
