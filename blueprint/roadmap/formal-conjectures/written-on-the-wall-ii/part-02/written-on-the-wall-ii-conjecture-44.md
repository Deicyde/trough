---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture44.conjecture44
statement: formalized
---

# Written on the Wall II - Conjecture 44

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 13 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture44.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture44.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture44.conjecture44`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000245&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000245&version=1).

> WOWII [Conjecture 44](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$,
>
> $$f(G) \ge \alpha(G) + \left\lfloor \tfrac{1}{2} \, \mathrm{ecc}_{\mathrm{avg}}(G) \right\rfloor,$$
>
> where $f(G)$ is the order of a largest induced forest, $\alpha(G)$ is the independence number, and
> $\mathrm{ecc}_{\mathrm{avg}}(G)$ is the average eccentricity.
>
> The claim is false. Take the vertices $0, \dots, 10$ and the edges $0\text{-}7$, $0\text{-}9$,
> $1\text{-}7$, $1\text{-}9$, $2\text{-}7$, $2\text{-}10$, $3\text{-}8$, $3\text{-}10$, $4\text{-}8$, $4\text{-}10$,
> $5\text{-}8$, $6\text{-}9$. Here $f = 9$, $\alpha = 7$ and $\mathrm{ecc}_{\mathrm{avg}} = 68/11$, so the right
> side is $7 + \lfloor 34/11 \rfloor = 10$.

```lean
theorem conjecture44 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected →
      let avgecc := (∑ v, ((G.eccent v).toNat : ℝ)) / Fintype.card α
      (G.indepNum : ℤ) + ⌊avgecc / 2⌋ ≤ G.largestInducedForestSize
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture44.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture44.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture44.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture44.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
