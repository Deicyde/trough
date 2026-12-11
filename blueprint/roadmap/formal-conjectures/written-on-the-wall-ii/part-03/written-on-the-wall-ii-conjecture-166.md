---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture166.conjecture166
statement: formalized
---

# Written on the Wall II - Conjecture 166

> *References:*
> - [E. DeLaViña, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html), entry 166 (2005).
> - [takumayellow/math-autoresearch, Lower bounds for the spanning-tree leaf number (p0010)](https://github.com/takumayellow/math-autoresearch/tree/c24c95c4e0f706f5e236ad6b5bd68ca9a851710c/papers/p0010_wowii_ls_lower_bounds).
>
> For a finite nontrivial connected simple graph $G$, let $L_s(G)$ denote the maximum number of
> leaves over all spanning trees of $G$, let $M(G) = \{v \mid \deg_G(v) = \Delta(G)\}$ denote the
> set of maximum-degree vertices, and let $N_G(M) \setminus M$ denote the external neighborhood of
> $M$ (vertices outside $M$ adjacent to at least one vertex of $M$). Conjecture 166 proposed that
>
> $$L_s(G) \ge \frac{|N_G(M) \setminus M|}{\sqrt{\mathrm{rad}(G)}}.$$
>
> The conjecture is **false**: there is a $20$-vertex connected subcubic graph of radius $5$ in
> which $6$ vertices have degree $3$ and all $14$ remaining vertices have degree $2$ and a neighbor
> in $M$, so $|N_G(M) \setminus M| = 14$, while two vertex-disjoint $4$-cycles force every spanning
> tree to have at most $6$ leaves ($L_s(G) = 6 < 14 / \sqrt{5}$, since $6^2 \cdot 5 = 180 < 196$).

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture166.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture166.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture166.conjecture166`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000010](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000010).

> WOWII [Conjecture 166](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html):
> does every finite nontrivial connected simple graph $G$ satisfy
> $L_s(G) \ge |N_G(M) \setminus M| / \sqrt{\mathrm{rad}(G)}$,
> where $M$ is the set of maximum-degree vertices of $G$?
>
> This is false: a $20$-vertex connected subcubic graph of radius $5$ satisfies
> $|N_G(M) \setminus M| = 14$ and $L_s(G) = 6$, whereas $14 / \sqrt{5} > 6$ ($196 > 5 \cdot 36$).
> The linked Palomar proof certifies the failure of the equivalent squared integer formulation on this graph.

```lean
theorem conjecture166 :
    ¬ ∀ (V : Type) [Fintype V] [DecidableEq V] [Nontrivial V]
      (G : SimpleGraph V) [DecidableRel G.Adj], G.Connected →
        ((externalMaxDegreeNeighbors G).card : ℝ) / Real.sqrt (G.radius.toNat : ℝ) ≤ Ls G
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture166.lean, line 69](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture166.lean#L69).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture166.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture166.lean)
- [E. DeLaViña, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
