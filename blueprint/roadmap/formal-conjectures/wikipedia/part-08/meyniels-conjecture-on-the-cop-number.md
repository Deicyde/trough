---
declaration: theorem
origin: cited
lean: MeynielConjecture.meyniel_conjecture, MeynielConjecture.meyniel_conjecture.variants.soft, MeynielConjecture.meyniel_conjecture.variants.scott_sudakov, MeynielConjecture.meyniel_conjecture.variants.tree
statement: formalized
---

# Meyniel's conjecture on the cop number

> *References:*
> * [Wikipedia](https://en.wikipedia.org/wiki/Cop_number)
> * [Fr87] Frankl, P. (1987). "Cops and robbers in graphs with large girth and Cayley graphs."
>   *Discrete Appl. Math.* 17, pp. 301--305.
> * [NW83] Nowakowski, R. and Winkler, P. (1983). "Vertex-to-vertex pursuit in a graph."
>   *Discrete Math.* 43, pp. 235--239.
> * [SS11] Scott, A. and Sudakov, B. (2011). "A bound for the cops and robbers problem."
>   *SIAM J. Discrete Math.* 25, pp. 1438--1442.
> * [BB12] Baird, W. and Bonato, A. (2012). "Meyniel's conjecture on the cop number: a survey."
>   *J. Comb.* 3, pp. 225--238.

*Quoted from [FormalConjectures/Wikipedia/MeynielConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/MeynielConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 4 research or textbook statements: 1 open and 3 solved. It also has 2 test statements and 4 API statements, counted here but not shown.

## `MeynielConjecture.meyniel_conjecture`

Open: stated without proof.

> **Meyniel's conjecture (c. 1985).**
>
> There is a universal constant `C` such that every connected graph on `n` vertices has cop
> number at most `C √n`: a team of `O(√n)` cops can always catch the robber in the game of cops
> and robbers. The conjecture was communicated by Meyniel to Frankl and first appeared in
> [Fr87]; see [BB12] for a survey.

```lean
theorem meyniel_conjecture :
    ∃ C : ℝ, 0 < C ∧ ∀ (V : Type) [Fintype V] (G : SimpleGraph V), G.Connected →
      (copNumber G : ℝ) ≤ C * Real.sqrt (Fintype.card V)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Wikipedia/MeynielConjecture.lean, line 113](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/MeynielConjecture.lean#L113).

## `MeynielConjecture.meyniel_conjecture.variants.soft`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-26-000031&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-26-000031&version=1).

> **The soft Meyniel conjecture.**
>
> There are constants `ε, C > 0` such that every connected graph on `n` vertices has cop number
> at most `C n^(1 - ε)`. Geneson's formalization proves the stronger bound `n^(2/3 + o(1))`.

```lean
theorem meyniel_conjecture.variants.soft :
    ∃ ε C : ℝ, 0 < ε ∧ 0 < C ∧ ∀ (V : Type) [Fintype V] (G : SimpleGraph V), G.Connected →
      (copNumber G : ℝ) ≤ C * (Fintype.card V : ℝ) ^ ((1 : ℝ) - ε)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Wikipedia/MeynielConjecture.lean, line 126](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/MeynielConjecture.lean#L126).

## `MeynielConjecture.meyniel_conjecture.variants.scott_sudakov`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000155](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000155).

> **Scott–Sudakov (2011).**
>
> Scott and Sudakov proved the upper bound `n / 2^((1 - o(1)) √(log₂ n))` for the cop number
> of a connected graph on `n` vertices. Lu and Peng obtained the same bound independently,
> as did Frieze, Krivelevich and Loh.
>
> *Reference:* [SS11].

```lean
theorem meyniel_conjecture.variants.scott_sudakov :
    ∃ f : ℕ → ℝ, Tendsto f atTop (nhds 0) ∧
      ∀ (V : Type) [Fintype V] (G : SimpleGraph V), G.Connected →
        (copNumber G : ℝ) ≤ (Fintype.card V : ℝ) /
          2 ^ ((1 - f (Fintype.card V)) * Real.sqrt (Real.logb 2 (Fintype.card V)))
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Wikipedia/MeynielConjecture.lean, line 142](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/MeynielConjecture.lean#L142).

## `MeynielConjecture.meyniel_conjecture.variants.tree`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-22-000011&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-22-000011&version=1).

> **Trees are cop-win (Nowakowski–Winkler 1983).**
>
> Every nonempty tree has cop number `1`: a single cop, always moving towards the robber, catches
> the robber on any connected acyclic graph. More generally, the cop-win graphs are exactly the
> dismantlable graphs.
>
> *Reference:* [NW83].

```lean
theorem meyniel_conjecture.variants.tree {V : Type} [Fintype V] [Nonempty V]
    (G : SimpleGraph V) (hc : G.Connected) (ha : G.IsAcyclic) :
    copNumber G = 1
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Wikipedia/MeynielConjecture.lean, line 160](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/MeynielConjecture.lean#L160).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/MeynielConjecture.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/MeynielConjecture.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Cop_number)
