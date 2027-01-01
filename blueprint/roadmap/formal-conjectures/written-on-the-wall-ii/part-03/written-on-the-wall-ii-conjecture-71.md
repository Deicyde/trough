---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture71.conjecture71
statement: formalized
---

# Written on the Wall II - Conjecture 71

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 13 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture71.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture71.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture71.conjecture71`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000245&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000245&version=1).

> WOWII [Conjecture 71](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$,
>
> $$\mathrm{tree}(G) \ge \left\lfloor \tfrac{1}{3} \, \mathrm{dist}_{\mathrm{avg}}(B, V) \right\rfloor
> + \lambda_{\max}(G),$$
>
> where $\mathrm{tree}(G)$ is the order of a largest induced tree, $B$ is the periphery,
> $\mathrm{dist}_{\mathrm{avg}}(B, V)$ is the average of the positive distances from a vertex of $B$ to a
> vertex, and $\lambda_{\max}(G)$ is the largest independence number of the subgraph induced by the
> neighbours of a vertex. The maximum is attained, so the claim says that every vertex $v$ satisfies
> the bound with $\lambda(v)$ in place of $\lambda_{\max}(G)$.
>
> The claim is false. This is the register's own counterexample ($27$ vertices). Take two paths
> $p_1 \dots p_5$ and $q_1 \dots q_5$, and a vertex $h$ adjacent to $p_5$ and $q_5$, with $p_5 q_5$ an
> edge. Join $h$ and a vertex $k$ to each of seven vertices $m_1, \dots, m_7$, and give $k$ eight
> leaves. Here $\mathrm{tree} = 16$, $B = \{p_1, q_1\}$, $\mathrm{dist}_{\mathrm{avg}}(B, V) = 163/26$ and
> $\lambda(k) = 15$, so the right side is $\lfloor 163/78 \rfloor + 15 = 17$.

```lean
theorem conjecture71 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected →
      let B := Finset.univ.filter fun v => v ∈ G.maxEccentricityVertices
      let PB := (B ×ˢ Finset.univ).filter fun p => 0 < G.dist p.1 p.2
      let avgB := (∑ p ∈ PB, (G.dist p.1 p.2 : ℝ)) / PB.card
      ∀ v, ⌊avgB / 3⌋ + indepNeighborsCard G v ≤ (G.largestInducedTreeSize : ℤ)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture71.lean, line 55](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture71.lean#L55).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture71.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture71.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
