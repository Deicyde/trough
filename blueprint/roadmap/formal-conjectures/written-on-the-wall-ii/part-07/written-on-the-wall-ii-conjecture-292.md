---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture292.conjecture292
statement: formalized
---

# Written on the Wall II - Conjecture 292

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 11 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture292.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture292.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture292.conjecture292`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000290&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000290&version=1).

> WOWII [Conjecture 292](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$ on $n > 2$ vertices,
>
> $$\gamma_t(G) \le k + \mathrm{res}(G),$$
>
> where $\gamma_t(G)$ is the total domination number, $\mathrm{res}(G)$ is the residue, and $k$ is the
> first step at which a zero appears in the Havel-Hakimi process: the least $i \ge 0$ such that
> applying `havelHakimiStep` $i$ times to the non-increasing degree sequence gives a list that contains
> $0$ or is empty.
>
> The claim is false. Take the star $K_{1,5}$ and attach a pendant path with two new vertices at each
> of its $6$ vertices ($18$ vertices, a tree). Here $\gamma_t = 12$, while $k = 3$ and the residue is
> $8$, so the right side is $11$.

```lean
theorem conjecture292 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected → 2 < Fintype.card α →
      let d := (Finset.univ.val.map fun v => G.degree v).sort (· ≥ ·)
      let k := sInf {i | 0 ∈ havelHakimiStep^[i] d ∨ havelHakimiStep^[i] d = []}
      G.totalDominationNumber ≤ k + G.residue
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture292.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture292.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture292.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture292.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
