---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture283.conjecture283
statement: formalized
---

# Written on the Wall II - Conjecture 283

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 11 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture283.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture283.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture283.conjecture283`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000290&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000290&version=1).

> WOWII [Conjecture 283](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$ on $n > 2$ vertices,
>
> $$\gamma_t(G) \le |N(A)| + \mu(G),$$
>
> where $\gamma_t(G)$ is the total domination number, $A$ is the set of vertices of minimum degree,
> $N(A)$ is the set of vertices adjacent to a vertex of $A$, and $\mu(G)$ is the matching number.
>
> The claim is false. Take the path $p_0 \dots p_8$, join a $5$-cycle by an edge to each of $p_0$,
> $p_2$, $p_4$, $p_6$ and $p_8$, and add a leaf at $p_4$ ($35$ vertices). The leaf is the only vertex
> of minimum degree, so $|A| = |N(A)| = 1$. Here $\mu = 15$ and $\gamma_t = 17$, while the right side
> is $16$.

```lean
theorem conjecture283 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected → 2 < Fintype.card α →
      let A := Finset.univ.filter fun v => G.degree v = G.minDegree
      let NA := Finset.univ.filter fun v => ∃ u ∈ A, G.Adj u v
      (G.totalDominationNumber : ℝ) ≤ NA.card + G.matchingNumber
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture283.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture283.lean#L49).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture283.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture283.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
