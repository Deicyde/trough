---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture427.conjecture427
statement: formalized
---

# Written on the Wall II - Conjecture 427

> Conjecture 427 (announced Dec. 8, 2010) in its corrected form states: let `G` be a connected
> graph on `n > 3` vertices, `C` the set of cut vertices and `P` the set of pendant vertices. Then
> `i(G) ≤ |E(C, V - C)| + FLOOR[(2/3)|E(G[V - N(P)])|]`, where `i(G)` is the independent domination
> number and `N(P)` is the set of vertices adjacent to a pendant vertex.
>
> The catalogue first posted the bound without saying what `C` and `P` were. Bhattacharjee gave
> counterexamples when `C` is read as the center or as the set of maximum-degree vertices [Bh26].
> On Nov. 2, 2026 the catalogue fixed `C` as the cut vertices and `P` as the pendant vertices, and
> reopened the conjecture. Bhattacharjee's graphs satisfy the corrected bound.
>
> The corrected conjecture is false [Hu26]. A family `G_d` on `6d` vertices has
> `i(G_d) - RHS(G_d) = d - 1 - ⌊2d/3⌋ ≥ 1` for `d ≥ 4`. The smallest member, `G_4`, is a clique on
> `a_0, ..., a_3` with a pendant vertex at each `a_i` and a path `a_i - u_i - v_i - c_i - y_i` hanging
> from each `a_i`. It has `24` vertices and `i(G_4) = 11`, while the right-hand side is `10`.
>
> *References:*
> - [E. DeLaViña, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/)
> - [Bh26] D. Bhattacharjee, [Counterexamples to five conjectures of Graffiti.pc on domination](https://hexagonmath.org/2610.00500v1), Hexagon preprint 2610.00500, 2026.
> - [Hu26] D. Huang, [Cliques with hanging paths refute Graffiti.pc Conjecture 427](https://github.com/p-form/wowii427-lean/blob/4aed1c62dbc8240610ab2eedb6caae566ff9713a/wowii427.pdf), 2026.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture427.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture427.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture427.conjecture427`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-30-000025&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-30-000025&version=1).

> WOWII [Conjecture 427](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/)
> (corrected form) is false.
>
> The bound `i(G) ≤ R` is stated as the existence of an independent dominating set with at most
> `R` vertices. Natural-number division by `3` is the floor. The linked Lean file refutes this
> statement with the `24`-vertex graph `G_4` [Hu26].

```lean
theorem conjecture427 :
    ¬ ∀ (β : Type) [Fintype β] [DecidableEq β] (G : SimpleGraph β) [DecidableRel G.Adj],
      G.Connected → 3 < Fintype.card β →
      ∃ D : Finset β, G.IsIndepSet (D : Set β) ∧ G.IsDominating (D : Set β) ∧
        D.card ≤ crossEdgeCount G (cutVertices G) +
          2 * inducedEdgeCount G (Finset.univ \ pendantNeighbors G) / 3
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture427.lean, line 87](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture427.lean#L87).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture427.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture427.lean)
- [E. DeLaViña, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/)
