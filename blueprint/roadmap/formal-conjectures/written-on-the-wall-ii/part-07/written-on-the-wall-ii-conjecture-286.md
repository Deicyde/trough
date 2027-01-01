---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture286.conjecture286
statement: formalized
---

# Written on the Wall II - Conjecture 286

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 11 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture286.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture286.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture286.conjecture286`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000290&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000290&version=1).

> WOWII [Conjecture 286](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$ on $n > 2$ vertices,
>
> $$\gamma_t(G) \le \mu(G) + |\{T(w) : T(w) = T_{\max}\}|,$$
>
> where $\gamma_t(G)$ is the total domination number, $\mu(G)$ is the matching number, $T(v)$ is the
> number of triangles at $v$, and $T_{\max}$ is the largest $T(v)$. Read literally, the set has one
> element. This statement uses the number of vertices $w$ with $T(w) = T_{\max}$ instead, which is at
> least $1$, so it is the weaker claim.
>
> The claim is false. Take the diamond $K_4 - e$, add a leaf at one of its two vertices of degree $3$,
> and attach a pendant path with two new vertices at each of these $5$ vertices ($15$ vertices). Here
> $\gamma_t = 10$ and $\mu = 7$, and exactly two vertices lie in the largest number of triangles,
> namely two. So the right side is $9$.

```lean
theorem conjecture286 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected → 2 < Fintype.card α →
      let T := Finset.univ.sup fun v => numTrianglesAtVertex G v
      (G.totalDominationNumber : ℝ) ≤
        G.matchingNumber + (Finset.univ.filter fun v => numTrianglesAtVertex G v = T).card
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture286.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture286.lean#L51).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture286.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture286.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
