---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture313.conjecture313
statement: formalized
---

# Written on the Wall II - Conjecture 313

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 11 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture313.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture313.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture313.conjecture313`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000290&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000290&version=1).

> WOWII [Conjecture 313](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$ on $n > 2$ vertices,
>
> $$\gamma_t(G) \le \mathrm{diam}(G) + |\{v : T(v) = T_{\min}\}|,$$
>
> where $\gamma_t(G)$ is the total domination number, $T(v)$ is the number of triangles at $v$, and
> $T_{\min}$ is the smallest $T(v)$.
>
> The claim is false. Take four vertical ladders with $h_1 = 3$, $h_2 = 5$, $h_3 = 5$ and
> $h_4 = 3$ squares. Ladder $t$ has vertices $a_{t,r}$ and $b_{t,r}$ for $0 \le r \le h_t$. Its edges
> are $a_{t,r} a_{t,r+1}$, $b_{t,r} b_{t,r+1}$ and $a_{t,r} b_{t,r+1}$ for $r < h_t$, and
> $a_{t,r} b_{t,r}$ for $r \le h_t$. Join the ladders at the bottom by the edges $b_{1,0} a_{2,0}$,
> $b_{2,0} a_{3,0}$ and $b_{3,0} a_{4,0}$, and add a leaf at $a_{1,0}$ and a leaf at $b_{4,0}$.
> This graph has $42$ vertices and $73$ edges. Here $\gamma_t = 15$, and the diameter is $12$,
> attained between the tops of the outer ladders. The two leaves are the only vertices in no
> triangle, so the right side is $14$.

```lean
theorem conjecture313 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected → 2 < Fintype.card α →
      let M := Finset.univ.filter fun v => ∀ w, numTrianglesAtVertex G v ≤ numTrianglesAtVertex G w
      G.totalDominationNumber ≤ G.diam + M.card
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture313.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture313.lean#L53).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture313.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture313.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
