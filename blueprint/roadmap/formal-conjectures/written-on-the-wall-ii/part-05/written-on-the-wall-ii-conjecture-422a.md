---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture422a.conjecture422a
statement: formalized
---

# Written on the Wall II - Conjecture 422a

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (last updated 2 December 2026) lists this conjecture as open. Akmal Bakhodirov's formal
> counterexample is registered on Palomar (PALOMAR-2026-12-03-000106).

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture422a.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture422a.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture422a.conjecture422a`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000106](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000106).

> WOWII [Conjecture 422a](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$ on $n > 3$ vertices,
>
> $$i(G) \le \alpha(G[V - M]) + 2 \left\lfloor \frac{|E(G[M])|}{3} \right\rfloor,$$
>
> where $i(G)$ is the independent domination number (the minimum size of an independent dominating
> set), $\alpha(H)$ is the independence number of $H$, and $M$ is the set of vertices of maximum
> degree.
>
> The claim is false: Akmal Bakhodirov gave a connected counterexample on 63 vertices, built from the Fano
> plane.

```lean
theorem conjecture422a :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected → 3 < Fintype.card α →
      let M := Finset.univ.filter fun v => G.degree v = G.maxDegree
      G.indepDominationNumber ≤
        (G.induce (↑Mᶜ : Set α)).indepNum + 2 * ((internalEdges G M).card / 3)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture422a.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture422a.lean#L49).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture422a.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture422a.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
