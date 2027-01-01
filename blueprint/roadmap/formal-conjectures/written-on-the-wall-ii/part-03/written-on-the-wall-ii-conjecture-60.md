---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture60.conjecture60
statement: formalized
---

# Written on the Wall II - Conjecture 60

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 13 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture60.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture60.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture60.conjecture60`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000111](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000111).

> WOWII [Conjecture 60](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$,
>
> $$f(G) \ge \gamma(G) + \left\lfloor \tfrac{1}{2} \, \mathrm{tree}(G) \right\rfloor,$$
>
> where $f(G)$ is the order of a largest induced forest, $\gamma(G)$ is the domination number, and
> $\mathrm{tree}(G)$ is the order of a largest induced tree.
>
> The claim is false. Take the vertices $0, \dots, 9$ and the edges $0\text{-}4$, $0\text{-}7$,
> $0\text{-}8$, $0\text{-}9$, $1\text{-}5$, $1\text{-}6$, $1\text{-}9$, $2\text{-}5$, $2\text{-}6$,
> $2\text{-}9$, $3\text{-}7$, $3\text{-}8$, $4\text{-}7$, $4\text{-}8$ and $5\text{-}9$. Here $f = 6$,
> $\gamma = 4$ and $\mathrm{tree} = 6$, so the right side is $7$.

```lean
theorem conjecture60 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected →
      G.dominationNumber + G.largestInducedTreeSize / 2 ≤ G.largestInducedForestSize
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture60.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture60.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture60.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture60.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
