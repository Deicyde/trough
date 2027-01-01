---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture83.conjecture83
statement: formalized
---

# Written on the Wall II - Conjecture 83

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 11 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture83.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture83.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture83.conjecture83`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000245&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000245&version=1).

> WOWII [Conjecture 83](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$,
>
> $$\mathrm{tree}(G) \ge 1 + \mathrm{dist}_{\mathrm{avg}}(C, V) \cdot \lambda_{\min}(G),$$
>
> where $\mathrm{tree}(G)$ is the order of a largest induced tree, $C$ is the center,
> $\mathrm{dist}_{\mathrm{avg}}(C, V)$ is the average of the positive distances from a vertex of $C$
> to a vertex, and $\lambda_{\min}(G)$ is the smallest independence number of the subgraph induced by
> the neighbours of a vertex. The minimum is attained, so the claim says that some vertex $v$
> satisfies the bound with $\lambda(v)$ in place of $\lambda_{\min}(G)$.
>
> The claim is false already for the $4$-cycle: $\mathrm{tree}(C_4) = 3$, while
> $\mathrm{dist}_{\mathrm{avg}}(C, V) = 4/3$ and $\lambda_{\min} = 2$, so the right side is $11/3$.

```lean
theorem conjecture83 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected →
      let C := Finset.univ.filter fun v => v ∈ G.center
      let PC := (C ×ˢ Finset.univ).filter fun p => 0 < G.dist p.1 p.2
      let avgC := (∑ p ∈ PC, (G.dist p.1 p.2 : ℝ)) / PC.card
      ∃ v, 1 + avgC * indepNeighborsCard G v ≤ G.largestInducedTreeSize
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture83.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture83.lean#L51).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture83.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture83.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
