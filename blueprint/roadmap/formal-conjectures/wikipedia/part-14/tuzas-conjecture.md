---
declaration: theorem
origin: cited
lean: TuzaConjecture.tuza_conjecture, TuzaConjecture.tuza_conjecture.variants.haxell, TuzaConjecture.tuza_conjecture.variants.wang, TuzaConjecture.tuza_conjecture.variants.maxDegree_le_ten
statement: formalized
---

# Tuza's conjecture

> *References:*
> * [Wikipedia](https://en.wikipedia.org/wiki/Tuza%27s_conjecture)
> * [Tu90] Tuza, Zs. (1990). "A conjecture on triangles of graphs." *Graphs Combin.* 6,
>   pp. 373--380.
> * [Ha99] Haxell, P. E. (1999). "Packing and covering triangles in graphs." *Discrete Math.*
>   195, pp. 251--254.
> * [Wa26] Wang, S. (2026). "A Bound Below 2.8 for Tuza's Conjecture."
>   [arXiv:2609.13831](https://arxiv.org/abs/2609.13831).
> * [Ka26] Kandasamy, A. (2026). "Tuza's Conjecture for Graphs of Maximum Degree at Most 10."
>   [arXiv:2610.15269](https://arxiv.org/abs/2610.15269).

*Quoted from [FormalConjectures/Wikipedia/TuzaConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/TuzaConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 4 research or textbook statements: 1 open and 3 solved. It also has 1 test statement and 2 API statements, counted here but not shown.

## `TuzaConjecture.tuza_conjecture`

Open: stated without proof.

> Tuza's conjecture (1981): every finite graph $G$ satisfies $\tau(G) \le 2\nu(G)$,
> where $\tau(G)$ is its triangle covering number and $\nu(G)$ is its triangle packing number.
> The bound would be sharp, for example for $K_4$ and $K_5$.

```lean
theorem tuza_conjecture {V : Type} [Fintype V] (G : SimpleGraph V) :
    triangleCoverNumber G ≤ 2 * trianglePackingNumber G
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/TuzaConjecture.lean, line 82](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/TuzaConjecture.lean#L82).

## `TuzaConjecture.tuza_conjecture.variants.haxell`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000175](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000175).

> Haxell (1999): every finite graph satisfies $\tau(G) \le (66/23)\nu(G)$.
>
> *Reference:* [Ha99].

```lean
theorem tuza_conjecture.variants.haxell {V : Type} [Fintype V] (G : SimpleGraph V) :
    (triangleCoverNumber G : ℝ) ≤ 66 / 23 * trianglePackingNumber G
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/TuzaConjecture.lean, line 93](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/TuzaConjecture.lean#L93).

## `TuzaConjecture.tuza_conjecture.variants.wang`

Solved: stated here without proof.

> Wang (2026): every finite simple graph satisfies $\tau(G) \le (165/59)\nu(G)$.
>
> *Reference:* [Wa26].

```lean
theorem tuza_conjecture.variants.wang {V : Type} [Fintype V] (G : SimpleGraph V) :
    (triangleCoverNumber G : ℝ) ≤ 165 / 59 * trianglePackingNumber G
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/TuzaConjecture.lean, line 103](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/TuzaConjecture.lean#L103).

## `TuzaConjecture.tuza_conjecture.variants.maxDegree_le_ten`

Solved: stated here without proof.

> Kandasamy (2026): every finite simple graph with maximum degree at most $10$ satisfies
> $\tau(G) \le 2\nu(G)$.
>
> *Reference:* [Ka26].

```lean
theorem tuza_conjecture.variants.maxDegree_le_ten {V : Type} [Fintype V]
    (G : SimpleGraph V) [DecidableRel G.Adj] (hΔ : G.maxDegree ≤ 10) :
    triangleCoverNumber G ≤ 2 * trianglePackingNumber G
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/TuzaConjecture.lean, line 114](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/TuzaConjecture.lean#L114).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/TuzaConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/TuzaConjecture.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Tuza%27s_conjecture)
