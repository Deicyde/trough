---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture165.conjecture165
statement: formalized
---

# Written on the Wall II - Conjecture 165

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (last updated 2 December 2026) lists this conjecture as open, with a proof submitted on
> 27 November 2026 that has not been reviewed. Ronak Patel's formal proof is registered on Palomar
> (PALOMAR-2026-11-28-000019).

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture165.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture165.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture165.conjecture165`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000019](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000019).

> WOWII [Conjecture 165](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html):
>
> For a simple connected graph $G$,
>
> $$L_s(G) \ge \left\lceil \sqrt{2 |N(M) \setminus M|} \right\rceil,$$
>
> where $L_s(G)$ is the maximum number of leaves of a spanning tree, $M$ is the set of vertices
> of maximum degree, and $N(M)$ is the set of vertices adjacent to a vertex of $M$.
>
> The bound holds: Ronak Patel gave a formal proof.

```lean
theorem conjecture165 (G : SimpleGraph α) [DecidableRel G.Adj] (h : G.Connected) :
    let M := Finset.univ.filter fun v => G.degree v = G.maxDegree
    let NM := Finset.univ.filter fun w => ∃ v ∈ M, G.Adj v w
    (⌈Real.sqrt (2 * (NM \ M).card)⌉ : ℝ) ≤ Ls G
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture165.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture165.lean#L51).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture165.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture165.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
