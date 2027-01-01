---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture401a.conjecture401a
statement: formalized
---

# Written on the Wall II - Conjecture 401a

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 9 December 2026) lists this conjecture as open. Zixuan He refuted it in a
> preprint: [doi:10.5281/zenodo.24665964](https://doi.org/10.5281/zenodo.24665964).

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture401a.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture401a.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture401a.conjecture401a`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000239](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000239).

> WOWII [Conjecture 401a](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$ on $n > 2$ vertices,
>
> $$\gamma_2(G) \le 1 + \left\lfloor \frac{T}{\mathrm{disp}_{\mathrm{avg}}} \right\rfloor,$$
>
> where $\gamma_2(G)$ is the 2-domination number (the minimum size of a set $D$ such that every
> vertex outside $D$ has at least two neighbours in $D$), $T = \max_v \mathrm{Tdist}(v)$ where
> $\mathrm{Tdist}(v)$ is the sum of the distances from $v$ to all vertices, and
> $\mathrm{disp}_{\mathrm{avg}}$ is the average over $v$ of the number of distinct degrees among
> the neighbours of $v$.
>
> The claim is false: Zixuan He gave a counterexample on 19 vertices. It is a clique
> $h_1, \dots, h_6$, vertices $a_j$ adjacent to $h_1, \dots, h_j$ for $2 \le j \le 6$, and eight
> leaves adjacent to $h_1$. Here $\gamma_2 = 10$, $T = 35$ and $\mathrm{disp}_{\mathrm{avg}} = 74/19$,
> so the right side is $9$.

```lean
theorem conjecture401a :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected → 2 < Fintype.card α →
      let Tmax := Finset.univ.sup fun v => ∑ w, G.dist v w
      let disp : α → ℕ := fun v => ((G.neighborFinset v).image fun w => G.degree w).card
      (G.kDominationNumber 2 : ℤ) ≤
        1 + ⌊(Tmax : ℝ) / ((∑ v, disp v : ℕ) / (Fintype.card α : ℝ))⌋
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture401a.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture401a.lean#L53).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture401a.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture401a.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
