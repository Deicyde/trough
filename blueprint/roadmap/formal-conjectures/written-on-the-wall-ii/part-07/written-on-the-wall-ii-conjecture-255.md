---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture255.conjecture255, WrittenOnTheWallII.GraphConjecture255.conjecture255.variants.at_most_ten_vertices, WrittenOnTheWallII.GraphConjecture255.conjecture255.variants.fixed_total_domination, WrittenOnTheWallII.GraphConjecture255.conjecture255.variants.fixed_total_domination_sharp
statement: formalized
---

# Written on the Wall II - Conjecture 255

> *References:*
> - [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](http://cms.dt.uh.edu/faculty/delavinae/research/wowII/)
> - [kiankyars/math, `OpenProblem/WOWII255.lean` (October 2026)](https://github.com/kiankyars/math/blob/44c055de24fb240a3a9d43fa562742de285bc3d5/OpenProblem/WOWII255.lean)
>   gives the earliest public counterexample we know of, on eleven vertices, with a Lean proof,
>   and reports that an exhaustive search finds none on at most ten vertices.
> - [burgerge/wowii255-total-domination (November 2026)](https://github.com/burgerge/wowii255-total-domination/tree/8a5466568fee28639d82208e08eebab3e3751df6)
>   proves in Lean that the least order of a counterexample is eleven and that the inequality
>   with the constant $2$ replaced by $c$ holds for all connected graphs on at least two vertices
>   exactly when $c \le 1$.
> - [T. Newton, Minimum-order counterexamples to Graffiti.pc Conjecture 256 and sharp bounds for
>   total domination (2026)](https://doi.org/10.5281/zenodo.24427699)
>   proves the covering bound $n \le (\gamma_t(G) - 1) M(G)$ used below, for the sibling
>   Conjecture 256.
> - [A. Manrique de Lara Martín, Smallest counterexamples and unbounded families for Graffiti.pc
>   Conjectures 108, 255, 382c and 393d (2026)](https://doi.org/10.5281/zenodo.24569378)
>   classifies the counterexamples on eleven vertices and finds the best constant for each value
>   of the total domination number.
>
> The conjecture is false. Take a path $a - b - c$, four pairwise adjacent vertices
> $x_1, \dots, x_4$ adjacent to $a$, four pairwise non-adjacent vertices $y_1, \dots, y_4$
> adjacent to $c$, and the edges $x_i y_i$; there are no other edges. This graph has eleven
> vertices. Every vertex has eccentricity two, so all eleven vertices are centers. Every edge $e$
> has $|N(e)| = 7$. The set $\{a, b, c\}$ is a total dominating set, so $\gamma_t(G) \le 3$,
> while the conjecture claims $\gamma_t(G) \ge 22/7$.
>
> Write $n$ for the number of vertices, $M(G)$ for the maximum of $|N(e)|$ and $C$ for the set of
> centers. A minimum total dominating set $D$ induces a graph without isolated vertices, so $D$
> is covered by at most $\gamma_t(G) - 1$ edges with both ends in $D$, and every vertex lies in
> $N(e)$ for one of them. Hence $|C| \le n \le (\gamma_t(G) - 1) M(G)$, so for graphs with
> $\gamma_t(G) = t$ the inequality holds with the constant $2$ replaced by $t/(t-1)$. For $t = 2$
> this is the conjectured constant. For $t \ge 3$ no larger constant works, so the constant $2$
> fails for every $t \ge 3$.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture255.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture255.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 4 research or textbook statements: 4 solved.

## `WrittenOnTheWallII.GraphConjecture255.conjecture255`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000011](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000011).

> WOWII [Conjecture 255](http://cms.dt.uh.edu/faculty/delavinae/research/wowII/)
> states that every simple connected graph $G$ satisfies
> $\gamma_t(G) \ge 2|C| / \max \{|N(e)| : e \text{ an edge of } G\}$,
> where $C$ is the set of centers of $G$.
>
> Here $\gamma_t(G)$ is the total domination number, a center is a vertex of minimum
> eccentricity, and $N(e)$ is the union of the open neighborhoods of the two ends of $e$.
> The source writes the maximum of $\{N(e)\}$; since $N(e)$ is a set, this is read as the
> maximum of $|N(e)|$. The statement is restricted to graphs with at least two vertices, so that
> $G$ has an edge and a total dominating set.
>
> The conjecture is false. The earliest counterexample we know of, on eleven vertices, is in
> `kiankyars/math` (October 2026). The linked Palomar entry proves in Lean that the least order
> of a counterexample is eleven (`WOWII255.smallest_counterexample_order`).

```lean
theorem conjecture255 :
    ¬ ∀ (V : Type) [Fintype V] [DecidableEq V] [Nontrivial V]
      (G : SimpleGraph V) [DecidableRel G.Adj],
      G.Connected →
        (2 * G.center.ncard : ℝ) / (maxEdgeNeighborhood G : ℝ) ≤ G.totalDominationNumber
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture255.lean, line 92](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture255.lean#L92).

## `WrittenOnTheWallII.GraphConjecture255.conjecture255.variants.at_most_ten_vertices`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000011](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000011).

> The inequality of WOWII Conjecture 255 holds for every connected graph on at least two and at
> most ten vertices. Together with the counterexample on eleven vertices, this shows that the
> least order of a counterexample is eleven.
>
> `kiankyars/math` reports an exhaustive computer search with this outcome.
> `burgerge/wowii255-total-domination` proves the statement in Lean
> (`WOWII255.bound_of_card_le_ten`), through the stronger bound $2n \le \gamma_t(G) M(G)$.
> The linked Palomar entry registers its consequence `WOWII255.smallest_counterexample_order`.

```lean
theorem conjecture255.variants.at_most_ten_vertices [Nontrivial V]
    (G : SimpleGraph V) [DecidableRel G.Adj]
    (hG : G.Connected) (hV : Fintype.card V ≤ 10) :
    (2 * G.center.ncard : ℝ) / (maxEdgeNeighborhood G : ℝ) ≤ G.totalDominationNumber
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture255.lean, line 111](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture255.lean#L111).

## `WrittenOnTheWallII.GraphConjecture255.conjecture255.variants.fixed_total_domination`

Proved here.

> A corrected form of WOWII Conjecture 255: every connected graph $G$ on at least two vertices
> satisfies $|C| \le (\gamma_t(G) - 1) \cdot \max_e |N(e)|$. Such a graph has $\gamma_t(G) \ge 2$,
> so the subtraction in `ℕ` is exact. For graphs with $\gamma_t(G) = t$ this is the conjectured
> inequality with the constant $2$ replaced by $t/(t-1)$.
>
> The proof is the covering argument of T. Newton for Conjecture 256, together with
> $|C| \le n$.

```lean
theorem conjecture255.variants.fixed_total_domination [Nontrivial V]
    (G : SimpleGraph V) [DecidableRel G.Adj] (hG : G.Connected) :
    G.center.ncard ≤ (G.totalDominationNumber - 1) * maxEdgeNeighborhood G
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture255.lean, line 127](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture255.lean#L127).

## `WrittenOnTheWallII.GraphConjecture255.conjecture255.variants.fixed_total_domination_sharp`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000239](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000239).

> The constant $t/(t-1)$ of `conjecture255.variants.fixed_total_domination` is best possible
> for every $t \ge 2$: for every $c > t/(t-1)$ there is a connected graph $G$ with
> $\gamma_t(G) = t$ and $\gamma_t(G) \cdot \max_e |N(e)| < c\,|C|$.
>
> For $t = 2$ the graph $K_2$ works. For $t \ge 3$ the graphs $F(t-1, s)$ of A. Manrique de Lara
> Martín (2026), for $s$ large, have diameter two, every vertex a center, and $\gamma_t = t$.

```lean
theorem conjecture255.variants.fixed_total_domination_sharp
    (t : ℕ) (ht : 2 ≤ t) (c : ℝ) (hc : (t : ℝ) / ((t : ℝ) - 1) < c) :
    ∃ (V : Type) (_ : Fintype V) (_ : DecidableEq V) (G : SimpleGraph V)
      (_ : DecidableRel G.Adj),
      G.Connected ∧ G.totalDominationNumber = t ∧
        (t * maxEdgeNeighborhood G : ℝ) < c * G.center.ncard
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture255.lean, line 185](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture255.lean#L185).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture255.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture255.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](http://cms.dt.uh.edu/faculty/delavinae/research/wowII/)
