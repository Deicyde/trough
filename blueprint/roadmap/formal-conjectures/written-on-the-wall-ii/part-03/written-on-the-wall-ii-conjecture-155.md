---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture155.conjecture155
statement: formalized
---

# Written on the Wall II - Conjecture 155

> *References:*
> - [E. DeLaViña, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html), entry 155 (August 8, 2005).
> - [takumayellow/math-autoresearch, Lower bounds for the spanning-tree leaf number (p0010)](https://github.com/takumayellow/math-autoresearch/tree/c24c95c4e0f706f5e236ad6b5bd68ca9a851710c/papers/p0010_wowii_ls_lower_bounds).
>
> For a finite nontrivial connected simple graph $G$ of radius $r = \mathrm{rad}(G)$, let
> $C(G) = \{v \mid \mathrm{ecc}(v) = r\}$ be the center of $G$, and for $v \in C(G)$ let
> $R(v) = \{w \mid \mathrm{dist}_G(v, w) = r\}$ be its radial circle. Conjecture 155 proposed that
> the maximum number $L_s(G)$ of leaves in a spanning tree satisfies
>
> $$L_s(G) \ge 1 + |\{|R(v)| \mid v \in C(G)\}|.$$
>
> The conjecture is **false**: there is a $16$-vertex connected graph of radius $3$ whose twelve
> center vertices realize all $9$ radial-circle orders $\{1, 2, 3, 4, 5, 6, 7, 8, 9\}$ (so the
> proposed lower bound is $1 + 9 = 10$), while a certificate of $17$ separating vertex cuts forces
> every spanning tree to have at least $7$ internal vertices and hence at most $9$ leaves
> ($L_s(G) = 9$).

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture155.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture155.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture155.conjecture155`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000013](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000013).

> WOWII [Conjecture 155](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html):
> does every finite nontrivial connected simple graph $G$ satisfy
> $L_s(G) \ge 1 + |\{|R(v)| \mid v \in C(G)\}|$,
> where $C(G)$ is the center of $G$ and $R(v)$ is the radial circle of $v$?
>
> This is false: a $16$-vertex connected graph of radius $3$ attains all $9$ radial-circle orders
> $1, \dots, 9$ across its centers while having $L_s(G) = 9 < 1 + 9 = 10$.

```lean
theorem conjecture155 :
    ¬ ∀ (V : Type) [Fintype V] [DecidableEq V] [Nontrivial V]
      (G : SimpleGraph V) [DecidableRel G.Adj], G.Connected →
        (1 + (radialCircleOrders G).card : ℝ) ≤ Ls G
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture155.lean, line 75](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture155.lean#L75).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture155.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture155.lean)
- [E. DeLaViña, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
