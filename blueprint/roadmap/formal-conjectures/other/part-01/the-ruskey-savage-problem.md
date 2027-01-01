---
declaration: theorem
origin: cited
lean: RuskeySavage.ruskey_savage, RuskeySavage.ruskey_savage.variants.perfect, RuskeySavage.ruskey_savage.variants.perfect_complete, RuskeySavage.ruskey_savage.variants.le_five, RuskeySavage.ruskey_savage.variants.quadratic, RuskeySavage.ruskey_savage.variants.five_directions, RuskeySavage.ruskey_savage.variants.two_factor, RuskeySavage.ruskey_savage.variants.long_cycle
statement: formalized
---

# The Ruskey–Savage problem

> Ruskey and Savage asked whether every matching of the hypercube $Q_n$, $n \ge 2$, extends to a
> Hamiltonian cycle of $Q_n$ [RS93]. The question is open; it is known for perfect matchings [Fi07],
> for $n \le 5$ [WZ18], for matchings with few edges [DF19] and for matchings using at most five
> directions [FH26]. Every matching extends to a $2$-factor [Fi19] and to a cycle through at least
> two thirds of the vertices [FM25].
>
> *References:*
> * [Open Problem Garden](https://www.openproblemgarden.org/op/matchings_extends_to_hamilton_cycles_in_hypercubes)
> * [RS93] Ruskey, F., Savage, C. (1993). "Hamilton cycles that extend transposition matchings in
>   Cayley graphs of $S_n$." *SIAM J. Discrete Math.* 6, pp. 152--166.
> * [Kr96] Kreweras, G. (1996). "Matchings and Hamiltonian cycles on hypercubes." *Bull. Inst.
>   Combin. Appl.* 16, pp. 87--91.
> * [Fi07] Fink, J. (2007). "Perfect matchings extend to Hamilton cycles in hypercubes."
>   *J. Combin. Theory Ser. B* 97, pp. 1074--1076.
> * [WZ18] Wang, F., Zhao, W. (2018). "Matchings extend to Hamiltonian cycles in 5-cube."
>   *Discuss. Math. Graph Theory* 38, pp. 217--231.
> * [DF19] Dvořák, T., Fink, J. (2019). "Gray codes extending quadratic matchings."
>   *J. Graph Theory* 90, pp. 123--136.
> * [Fi19] Fink, J. (2019). "Matchings extend into 2-factors in hypercubes." *Combinatorica* 39,
>   pp. 77--84.
> * [FM25] Fink, J., Mütze, T. (2025). "Matchings in hypercubes extend to long cycles."
>   *SIAM J. Discrete Math.* 39, pp. 1826--1854.
>   [arXiv:2401.01769](https://arxiv.org/abs/2401.01769)
> * [FH26] Fink, J., Hotmar, V. (2026). "Matchings with five directions in hypercubes extend to
>   Hamilton cycles and paths with prescribed ends." *Lecture Notes in Comput. Sci.*,
>   pp. 258--269. [arXiv:2501.19029](https://arxiv.org/abs/2501.19029)
> * [LW26] Lü, H., Wu, T. (2026). "On the complexity of extending prescribed linear forests to
>   Hamiltonian cycles in hypercubes." [arXiv:2611.11476](https://arxiv.org/abs/2611.11476)

*Quoted from [FormalConjectures/Other/RuskeySavage.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/RuskeySavage.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 8 research or textbook statements: 1 open and 7 solved.

## `RuskeySavage.ruskey_savage`

Open: stated without proof.

> **The Ruskey–Savage problem.** Does every matching of the hypercube $Q_n$, $n \ge 2$, extend to
> a Hamiltonian cycle of $Q_n$ [RS93]?

```lean
theorem ruskey_savage :
    ∀ n : ℕ, 2 ≤ n → ∀ M : (hypercube n).Subgraph, M.IsMatching →
      ∃ (a : Fin n → Bool) (p : (hypercube n).Walk a a),
        p.IsHamiltonianCycle ∧ M.edgeSet ⊆ p.edgeSet
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/RuskeySavage.lean, line 64](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/RuskeySavage.lean#L64).

## `RuskeySavage.ruskey_savage.variants.perfect`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000059](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000059).

> Every perfect matching of $Q_n$, $n \ge 2$, extends to a Hamiltonian cycle [Fi07]. This was
> conjectured by Kreweras [Kr96].

```lean
theorem ruskey_savage.variants.perfect (n : ℕ) (hn : 2 ≤ n) (M : (hypercube n).Subgraph)
    (hM : M.IsPerfectMatching) :
    ∃ (a : Fin n → Bool) (p : (hypercube n).Walk a a),
      p.IsHamiltonianCycle ∧ M.edgeSet ⊆ p.edgeSet
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/RuskeySavage.lean, line 74](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/RuskeySavage.lean#L74).

## `RuskeySavage.ruskey_savage.variants.perfect_complete`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000059](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000059).

> The strong form of [Fi07]: every perfect matching of the complete graph on the vertices of
> $Q_n$, $n \ge 2$, extends to a Hamiltonian cycle whose other edges are edges of $Q_n$
> (see [FM25, Theorem 2]).

```lean
theorem ruskey_savage.variants.perfect_complete (n : ℕ) (hn : 2 ≤ n)
    (M : (⊤ : SimpleGraph (Fin n → Bool)).Subgraph) (hM : M.IsPerfectMatching) :
    ∃ (a : Fin n → Bool) (p : (⊤ : SimpleGraph (Fin n → Bool)).Walk a a),
      p.IsHamiltonianCycle ∧ M.edgeSet ⊆ p.edgeSet ∧
        p.edgeSet \ M.edgeSet ⊆ (hypercube n).edgeSet
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/RuskeySavage.lean, line 85](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/RuskeySavage.lean#L85).

## `RuskeySavage.ruskey_savage.variants.le_five`

Solved: stated here without proof.

> The answer is yes for $n \le 5$: the cases $n \le 4$ are due to Fink (see [LW26]) and the
> case $n = 5$ to Wang and Zhao [WZ18].

```lean
theorem ruskey_savage.variants.le_five (n : ℕ) (hn : 2 ≤ n) (hn' : n ≤ 5)
    (M : (hypercube n).Subgraph) (hM : M.IsMatching) :
    ∃ (a : Fin n → Bool) (p : (hypercube n).Walk a a),
      p.IsHamiltonianCycle ∧ M.edgeSet ⊆ p.edgeSet
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/RuskeySavage.lean, line 95](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/RuskeySavage.lean#L95).

## `RuskeySavage.ruskey_savage.variants.quadratic`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000003](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000003).

> Every matching of $Q_n$, $n \ge 2$, with at most $n^2/16 + n/4$ edges extends to a
> Hamiltonian cycle [DF19].

```lean
theorem ruskey_savage.variants.quadratic (n : ℕ) (hn : 2 ≤ n) (M : (hypercube n).Subgraph)
    (hM : M.IsMatching) (hcard : 16 * M.edgeSet.ncard ≤ n ^ 2 + 4 * n) :
    ∃ (a : Fin n → Bool) (p : (hypercube n).Walk a a),
      p.IsHamiltonianCycle ∧ M.edgeSet ⊆ p.edgeSet
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/RuskeySavage.lean, line 105](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/RuskeySavage.lean#L105).

## `RuskeySavage.ruskey_savage.variants.five_directions`

Solved: stated here without proof.

> Every matching of $Q_n$, $n \ge 2$, whose edges use at most five directions extends to a
> Hamiltonian cycle [FH26]. The proof is computer-assisted.

```lean
theorem ruskey_savage.variants.five_directions (n : ℕ) (hn : 2 ≤ n)
    (M : (hypercube n).Subgraph) (hM : M.IsMatching)
    (hdir : {i : Fin n | ∃ u v, M.Adj u v ∧ u i ≠ v i}.ncard ≤ 5) :
    ∃ (a : Fin n → Bool) (p : (hypercube n).Walk a a),
      p.IsHamiltonianCycle ∧ M.edgeSet ⊆ p.edgeSet
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/RuskeySavage.lean, line 114](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/RuskeySavage.lean#L114).

## `RuskeySavage.ruskey_savage.variants.two_factor`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000018](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000018).

> Every matching of $Q_n$, $n \ge 2$, extends to a $2$-factor, that is, a spanning subgraph
> in which every vertex has degree $2$ [Fi19].

```lean
theorem ruskey_savage.variants.two_factor (n : ℕ) (hn : 2 ≤ n) (M : (hypercube n).Subgraph)
    (hM : M.IsMatching) :
    ∃ F : (hypercube n).Subgraph, F.IsSpanning ∧ (∀ v, (F.neighborSet v).ncard = 2) ∧
      M.edgeSet ⊆ F.edgeSet
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/RuskeySavage.lean, line 125](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/RuskeySavage.lean#L125).

## `RuskeySavage.ruskey_savage.variants.long_cycle`

Solved: stated here without proof.

> Every matching of $Q_n$, $n \ge 2$, extends to a cycle of length at least $2^{n+1}/3$, that
> is, through at least two thirds of the vertices [FM25, Theorem 6].

```lean
theorem ruskey_savage.variants.long_cycle (n : ℕ) (hn : 2 ≤ n) (M : (hypercube n).Subgraph)
    (hM : M.IsMatching) :
    ∃ (a : Fin n → Bool) (p : (hypercube n).Walk a a),
      p.IsCycle ∧ M.edgeSet ⊆ p.edgeSet ∧ 2 ^ (n + 1) ≤ 3 * p.length
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/RuskeySavage.lean, line 134](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/RuskeySavage.lean#L134).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Other/RuskeySavage.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/RuskeySavage.lean)
- [Open Problem Garden](https://www.openproblemgarden.org/op/matchings_extends_to_hamilton_cycles_in_hypercubes)
