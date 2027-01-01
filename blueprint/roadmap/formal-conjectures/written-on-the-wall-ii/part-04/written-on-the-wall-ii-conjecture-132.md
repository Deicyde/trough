---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture132.conjecture132
statement: formalized
---

# Written on the Wall II - Conjecture 132

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 13 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture132.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture132.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture132.conjecture132`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000111](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000111).

> WOWII [Conjecture 132](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$,
>
> $$\mathrm{path}(G) \ge \frac{2 \, \mathrm{rad}(G)}{|N(A)|},$$
>
> where $\mathrm{path}(G)$ is the order of a largest induced path, $\mathrm{rad}(G)$ is the radius,
> $A$ is the set of vertices of minimum degree, and $N(A)$ is the set of vertices adjacent to a vertex
> of $A$.
>
> The claim is false. Take the vertices $0, \dots, 10$ and the edges $0\text{-}1$, $0\text{-}2$,
> $1\text{-}2$, $2\text{-}3$, $2\text{-}4$, $2\text{-}5$, $2\text{-}6$, $3\text{-}7$, $3\text{-}8$,
> $4\text{-}7$, $4\text{-}8$, $5\text{-}7$, $5\text{-}9$, $6\text{-}7$, $6\text{-}9$ and
> $7\text{-}10$. Here $\mathrm{path} = 5$, $\mathrm{rad} = 3$, $A = \{10\}$ and $N(A) = \{7\}$, so the
> right side is $6$.

```lean
theorem conjecture132 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected →
      let A := Finset.univ.filter fun v => G.degree v = G.minDegree
      let NA := Finset.univ.filter fun v => ∃ u ∈ A, G.Adj u v
      (2 * G.radius.toNat : ℝ) / NA.card ≤ G.path
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture132.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture132.lean#L52).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture132.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture132.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
