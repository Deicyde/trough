---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture234.conjecture234
statement: formalized
---

# Written on the Wall II - Conjecture 234

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 11 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture234.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/WrittenOnTheWallII/GraphConjecture234.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture234.conjecture234`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000122](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000122).

> WOWII [Conjecture 234](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$,
>
> $$\gamma_t(G) \ge \frac{\mathrm{ecc}(B)}{\mathrm{modemin}(G)},$$
>
> where $\gamma_t(G)$ is the total domination number, $B$ is the periphery (the vertices of maximum
> eccentricity), $\mathrm{ecc}(B)$ is the largest distance from a vertex outside $B$ to $B$, and
> $\mathrm{modemin}(G)$ is the smallest most frequent degree.
>
> The claim is false. Take a vertex $r$ with three branches: a path $r a b c$ where $c$ carries three
> leaves, a path $r x y$ where $y$ carries a leaf and a pendant path of length $2$, and a path of
> length $3$ ($15$ vertices, a tree). Here $\gamma_t = 6$ and $\mathrm{ecc}(B) = 7$. The degrees $1$
> and $2$ both occur $6$ times, so the smallest most frequent degree is $1$ and the right side is $7$.

```lean
theorem conjecture234 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected → 2 ≤ Fintype.card α →
      let B := Finset.univ.filter fun v => v ∈ G.maxEccentricityVertices
      let eccB := (Finset.univ.filter fun v => v ∉ B).sup fun v =>
        sInf {d | ∃ x ∈ B, G.dist x v = d}
      let f : ℕ → ℕ := fun d => (Finset.univ.filter fun v => G.degree v = d).card
      let modemin := sInf {d | ∃ v, (∀ u, f (G.degree u) ≤ f (G.degree v)) ∧ G.degree v = d}
      (eccB : ℝ) / modemin ≤ G.totalDominationNumber
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture234.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/WrittenOnTheWallII/GraphConjecture234.lean#L52).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture234.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/WrittenOnTheWallII/GraphConjecture234.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
