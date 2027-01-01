---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture336.conjecture336
statement: formalized
---

# Written on the Wall II - Conjecture 336

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 11 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture336.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture336.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture336.conjecture336`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000290&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000290&version=1).

> WOWII [Conjecture 336](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a tree $T$ on $n > 2$ vertices,
>
> $$\gamma_t(T) \le \mathrm{isolates}(\langle S \rangle) + \gamma(T) + |E_B(T)|,$$
>
> where $\gamma_t(T)$ and $\gamma(T)$ are the total domination and domination numbers, $S$ is the set
> of support vertices (the vertices adjacent to a leaf), $\mathrm{isolates}(\langle S \rangle)$ is the
> number of vertices of $S$ with no neighbour in $S$, and $E_B(T)$ is the set of edges whose two ends
> have the same degree.
>
> The claim is false. Take a vertex $r$ with three neighbours $a$, $b$, $c$. Give $a$ a neighbour $x$
> with two further neighbours $y_1$, $y_2$, and join each $y_i$ to a vertex $z_i$ that carries two
> leaves. Give each of $b$ and $c$ a neighbour $s$ that carries a leaf and a pendant path of length
> $2$ ($21$ vertices). Here $\gamma_t = 10$, while $\mathrm{isolates}(\langle S \rangle) = 2$,
> $\gamma = 7$ and no edge joins two vertices of the same degree, so the right side is $9$.

```lean
theorem conjecture336 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.IsTree → 2 < Fintype.card α →
      let S := Finset.univ.filter fun v => ∃ u, G.Adj v u ∧ G.degree u = 1
      let EB := G.edgeFinset.filter fun e => ∀ u ∈ e, ∀ v ∈ e, G.degree u = G.degree v
      G.totalDominationNumber ≤
        (S.filter fun v => ∀ u ∈ S, ¬ G.Adj v u).card + G.dominationNumber + EB.card
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture336.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture336.lean#L53).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture336.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture336.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
