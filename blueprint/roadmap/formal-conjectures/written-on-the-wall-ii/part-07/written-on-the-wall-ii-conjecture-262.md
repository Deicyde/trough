---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture262.conjecture262
statement: formalized
---

# Written on the Wall II - Conjecture 262

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 11 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture262.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture262.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture262.conjecture262`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000053](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000053).

> WOWII [Conjecture 262](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a tree $T$, $\gamma_t(T) \ge \frac{1}{2} |N(S)|$, where $\gamma_t(T)$ is the total
> domination number, $S$ is the set of vertices of degree $2$, and $N(S)$ is the set of vertices
> adjacent to a vertex of $S$.
>
> The claim is false. Take a vertex with three pendant paths with $5$, $5$ and $6$ edges ($17$
> vertices). Every vertex is adjacent to a vertex of degree $2$, so $|N(S)| = 17$, while $\gamma_t =
> 8$.

```lean
theorem conjecture262 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.IsTree → 2 ≤ Fintype.card α →
      let S := Finset.univ.filter fun v => G.degree v = 2
      let NS := Finset.univ.filter fun v => ∃ u ∈ S, G.Adj u v
      (NS.card : ℝ) / 2 ≤ G.totalDominationNumber
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture262.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture262.lean#L49).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture262.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture262.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
