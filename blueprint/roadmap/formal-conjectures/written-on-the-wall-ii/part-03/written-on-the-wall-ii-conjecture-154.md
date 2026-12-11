---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture154.conjecture154
statement: formalized
---

# Written on the Wall II - Conjecture 154

> *References:*
> - [E. DeLaViña, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html), entry 154 (August 8, 2005).
> - [takumayellow/math-autoresearch, Lower bounds for the spanning-tree leaf number (p0010)](https://github.com/takumayellow/math-autoresearch/tree/c24c95c4e0f706f5e236ad6b5bd68ca9a851710c/papers/p0010_wowii_ls_lower_bounds).
>
> For a finite nontrivial connected simple graph $G$ of radius $r = \mathrm{rad}(G)$, let
> $C(G) = \{v \mid \mathrm{ecc}(v) = r\}$ be the center of $G$, and for $v \in C(G)$ let
> $R(v) = \{w \mid \mathrm{dist}_G(v, w) = r\}$ be its radial circle. Conjecture 154 proposed that
> the maximum number $L_s(G)$ of leaves in a spanning tree satisfies
>
> $$L_s(G) \ge \frac{1 + \max_{v \in C(G)} |R(v)|}{\min_{v \in C(G)} |R(v)|}.$$
>
> The conjecture is **false**: there is a $15$-vertex connected graph of radius $3$ whose seven
> center vertices have radial-circle orders $\{1, 4, 5, 6, 8\}$ ($\max |R(v)| = 8$ and
> $\min |R(v)| = 1$, giving a proposed bound of $(1 + 8) / 1 = 9$), while three internally disjoint
> paths between two branch vertices force $L_s(G) = 8$.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture154.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture154.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved. It also has 1 API statement, counted here but not shown.

## `WrittenOnTheWallII.GraphConjecture154.conjecture154`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000012](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000012).

> WOWII [Conjecture 154](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html):
> does every finite nontrivial connected simple graph $G$ satisfy
> $L_s(G) \ge (1 + \max_{v \in C(G)} |R(v)|) / \min_{v \in C(G)} |R(v)|$,
> where $C(G)$ is the center of $G$ and $R(v)$ is the radial circle of $v$?
>
> This is false: a $15$-vertex connected graph of radius $3$ attains radial-circle orders
> $\{1, 4, 5, 6, 8\}$ over its centers and has $L_s(G) = 8 < (1 + 8) / 1 = 9$.
> The linked Palomar proof certifies the failure of the equivalent cross-multiplied inequality on this graph.

```lean
theorem conjecture154 :
    ¬ ∀ (V : Type) [Fintype V] [DecidableEq V] [Nontrivial V]
      (G : SimpleGraph V) [DecidableRel G.Adj], G.Connected →
        ((1 + (radialCircleOrders G).max' (radialCircleOrders_nonempty G) : ℕ) : ℝ) /
          ((radialCircleOrders G).min' (radialCircleOrders_nonempty G) : ℝ) ≤ Ls G
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture154.lean, line 84](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture154.lean#L84).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture154.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture154.lean)
- [E. DeLaViña, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
