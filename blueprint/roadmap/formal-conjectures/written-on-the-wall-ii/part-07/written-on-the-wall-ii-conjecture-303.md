---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture303.conjecture303
statement: formalized
---

# Written on the Wall II - Conjecture 303

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 11 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture303.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture303.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture303.conjecture303`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000290&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000290&version=1).

> WOWII [Conjecture 303](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$ on $n > 2$ vertices,
>
> $$\gamma_t(G) \le \deg_{\mathrm{avg}}(C) + |\{v : \bar\lambda(v) = \bar\lambda_{\max}\}|,$$
>
> where $\gamma_t(G)$ is the total domination number, $C$ is the center of $G$,
> $\deg_{\mathrm{avg}}(C)$ is the average degree in $G$ of the vertices of $C$, $\bar\lambda(v)$ is
> the independence number of the neighbourhood of $v$ in the complement $\overline{G}$, and
> $\bar\lambda_{\max}$ is its largest value.
>
> The claim is false. Take $K_5$, join two of its vertices by a new path of length $3$, and attach a
> pendant path with two new vertices at each of these $7$ vertices ($21$ vertices). Here
> $\gamma_t = 14$. The center has $7$ vertices with average degree $33/7$, and in the complement the
> largest local independence is $5$, attained by $9$ vertices. So the right side is $96/7$.

```lean
theorem conjecture303 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected → 2 < Fintype.card α →
      let C := Finset.univ.filter fun v => v ∈ G.center
      let M := Finset.univ.filter fun v =>
        ∀ w, indepNeighborsCard Gᶜ w ≤ indepNeighborsCard Gᶜ v
      (G.totalDominationNumber : ℝ) ≤ (∑ v ∈ C, (G.degree v : ℝ)) / C.card + M.card
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture303.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture303.lean#L52).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture303.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture303.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
