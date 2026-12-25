---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture270.conjecture270
statement: formalized
---

# Written on the Wall II - Conjecture 270

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 11 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture270.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/WrittenOnTheWallII/GraphConjecture270.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture270.conjecture270`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000053](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000053).

> WOWII [Conjecture 270](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$ with $\delta(G) \le 3$,
>
> $$\gamma_t(G) \ge \frac{|S|}{2},$$
>
> where $\gamma_t(G)$ is the total domination number, $\delta(G)$ is the minimum degree,
> $\mathrm{even}(v)$ is the number of vertices at even distance from $v$ (including $v$), and $S$ is
> the set of vertices $v$ at which $\mathrm{even}(v)$ is largest.
>
> The claim is false for the star $K_{1,5}$: $\gamma_t(K_{1,5}) = 2$, while each leaf has
> $\mathrm{even} = 5$ and the centre has $\mathrm{even} = 1$, so $|S| / 2 = 5/2$.

```lean
theorem conjecture270 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected → 2 ≤ Fintype.card α → G.minDegree ≤ 3 →
      let S := Finset.univ.filter fun v => ∀ w, distEven G w ≤ distEven G v
      (S.card : ℝ) / 2 ≤ G.totalDominationNumber
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture270.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/WrittenOnTheWallII/GraphConjecture270.lean#L49).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture270.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/WrittenOnTheWallII/GraphConjecture270.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
