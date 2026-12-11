---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture422d.conjecture422d
statement: formalized
---

# Written on the Wall II - Conjecture 422d

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (last updated 2 December 2026) lists this conjecture as open, with a counterexample
> submitted on 28 November 2026 that has not been reviewed. Ronak Patel's formal counterexample is
> registered on Palomar (PALOMAR-2026-11-28-000020).

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture422d.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture422d.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture422d.conjecture422d`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000020](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000020).

> WOWII [Conjecture 422d](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$ on $n > 3$ vertices,
>
> $$i(G) \le \alpha(G[V - D]) + \left\lfloor \frac{|E(G[D])| + 1}{3} \right\rfloor,$$
>
> where $i(G)$ is the independent domination number (the minimum size of an independent dominating
> set), $\alpha(H)$ is the independence number of $H$, and $D$ is the set of vertices $v$ whose
> closed neighbourhood $N[v]$ contains $N[u]$ for some vertex $u \ne v$.
>
> The claim is false: Ronak Patel gave a connected counterexample on 16 vertices.

```lean
theorem conjecture422d :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected → 3 < Fintype.card α →
      let D := Finset.univ.filter fun v => ∃ u, u ≠ v ∧
        insert u (G.neighborFinset u) ⊆ insert v (G.neighborFinset v)
      G.indepDominationNumber ≤
        (G.induce (↑Dᶜ : Set α)).indepNum + ((internalEdges G D).card + 1) / 3
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture422d.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture422d.lean#L49).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture422d.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture422d.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
