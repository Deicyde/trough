---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture66.conjecture66, WrittenOnTheWallII.GraphConjecture66.conjecture66_global, WrittenOnTheWallII.GraphConjecture66.conjecture66_floor, WrittenOnTheWallII.GraphConjecture66.conjecture66_floor_global
statement: formalized
---

# Written on the Wall II - Conjecture 66

> *References:*
> - [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](http://cms.dt.uh.edu/faculty/delavinae/research/wowII/)
> - [D. Bhattacharjee, A counterexample to a conjecture of Graffiti.pc on the forest number](https://hexagonmath.org/pdf/2610.00501v1)
>
> The conjecture bounds the forest number $f(G)$ of a connected graph from below by
> $2\lceil \mathrm{em}(\overline G)/\deg_{\mathrm{avg}}(G)\rceil$, where $\mathrm{em}$ is the
> even mode. Its definition admits two readings: the smallest even degree among the even
> degrees of greatest frequency, or the smallest even degree among the degrees of greatest
> frequency overall. The ceiling in the statement may also have been meant as a floor.
> All four combinations are false.
>
> Bhattacharjee refutes them with chains of $K_4$'s (56 vertices for all four readings).
> The counterexample in the linked Palomar proof is smaller: twelve disjoint triangles and a hub joined by
> one edge to one vertex of each triangle. It has $37$ vertices and $48$ edges, and its forest
> number is $25$ (at most two vertices of each triangle, plus the hub). Its complement has
> the even degree $34$ as the unique most frequent degree, and
> $34\cdot 37/96$ gives right-hand sides $28$ (ceiling) and $26$ (floor), both above $25$.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture66.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/WrittenOnTheWallII/GraphConjecture66.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 4 research or textbook statements: 4 solved.

## `WrittenOnTheWallII.GraphConjecture66.conjecture66`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-13-000026](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-13-000026).

> Graffiti.pc Conjecture 66 as printed (ceiling, first reading of the even mode) is false.

```lean
theorem conjecture66 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj]
      (_ : G.Connected) (d : ℕ), IsEvenMode Gᶜ d →
      2 * ⌈ratio G d⌉ ≤ (G.largestInducedForestSize : ℤ)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture66.lean, line 75](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/WrittenOnTheWallII/GraphConjecture66.lean#L75).

## `WrittenOnTheWallII.GraphConjecture66.conjecture66_global`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-13-000026](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-13-000026).

> The ceiling version with the second reading of the even mode is false.

```lean
theorem conjecture66_global :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj]
      (_ : G.Connected) (d : ℕ), IsEvenModeGlobal Gᶜ d →
      2 * ⌈ratio G d⌉ ≤ (G.largestInducedForestSize : ℤ)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture66.lean, line 84](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/WrittenOnTheWallII/GraphConjecture66.lean#L84).

## `WrittenOnTheWallII.GraphConjecture66.conjecture66_floor`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-13-000026](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-13-000026).

> The floor version with the first reading of the even mode is false.

```lean
theorem conjecture66_floor :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj]
      (_ : G.Connected) (d : ℕ), IsEvenMode Gᶜ d →
      2 * ⌊ratio G d⌋ ≤ (G.largestInducedForestSize : ℤ)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture66.lean, line 93](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/WrittenOnTheWallII/GraphConjecture66.lean#L93).

## `WrittenOnTheWallII.GraphConjecture66.conjecture66_floor_global`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-13-000026](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-13-000026).

> The floor version with the second reading of the even mode is false. All four readings
> fail simultaneously at one 37-vertex graph.

```lean
theorem conjecture66_floor_global :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj]
      (_ : G.Connected) (d : ℕ), IsEvenModeGlobal Gᶜ d →
      2 * ⌊ratio G d⌋ ≤ (G.largestInducedForestSize : ℤ)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture66.lean, line 103](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/WrittenOnTheWallII/GraphConjecture66.lean#L103).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture66.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/WrittenOnTheWallII/GraphConjecture66.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](http://cms.dt.uh.edu/faculty/delavinae/research/wowII/)
