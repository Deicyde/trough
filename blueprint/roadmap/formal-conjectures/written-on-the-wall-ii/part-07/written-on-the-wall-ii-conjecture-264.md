---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture264.conjecture264
statement: formalized
---

# Written on the Wall II - Conjecture 264

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 11 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture264.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture264.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture264.conjecture264`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000122](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000122).

> WOWII [Conjecture 264](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$,
>
> $$\gamma_t(G) \ge \left\lfloor \overline{d}(C) + \overline{d}(B) \right\rfloor,$$
>
> where $\gamma_t(G)$ is the total domination number, $C$ and $B$ are the center and the periphery,
> and $\overline{d}(X)$ is the average over the vertices $v$ outside $X$ of the distance from $v$ to
> $X$ ($0$ if $X$ contains every vertex).
>
> The claim is false. Take a vertex $r$ with three branches: a path $r a b c$ where $c$ carries two
> leaves, a path of length $4$, and a path $r x y$ where $y$ carries five leaves ($17$ vertices, a
> tree). Here $\gamma_t = 6$, while $\overline{d}(C) = 21/8$ and $\overline{d}(B) = 31/7$, so the
> right side is $7$.

```lean
theorem conjecture264 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected → 2 ≤ Fintype.card α →
      let C := Finset.univ.filter fun v => v ∈ G.center
      let B := Finset.univ.filter fun v => v ∈ G.maxEccentricityVertices
      let avg : Finset α → ℝ := fun X =>
        (∑ v ∈ Finset.univ.filter (· ∉ X), (sInf {d | ∃ x ∈ X, G.dist x v = d} : ℝ)) /
          (Finset.univ.filter (· ∉ X)).card
      ⌊avg C + avg B⌋ ≤ (G.totalDominationNumber : ℤ)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture264.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture264.lean#L52).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture264.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture264.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
