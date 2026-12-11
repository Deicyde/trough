---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture395a.conjecture395a
statement: formalized
---

# Written on the Wall II - Conjecture 395a

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 9 December 2026) lists this conjecture as open, with a counterexample
> submitted on 28 November 2026 that has not been reviewed.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture395a.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture395a.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `WrittenOnTheWallII.GraphConjecture395a.conjecture395a`

Open: stated without proof.

> WOWII [Conjecture 395a](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html):
>
> For a simple connected graph $G$ on $n > 2$ vertices,
>
> $$\gamma_2(G) \le |M| + \mu(G[V - A_\delta]) + \mu(G[N(A_2)]),$$
>
> where $\gamma_2(G)$ is the 2-domination number (the minimum size of a set $D$ such that every
> vertex outside $D$ has at least two neighbours in $D$), $M$ is the set of vertices whose degree is
> the smallest mode of the degree sequence, $\mu(H)$ is the matching number of $H$, $A_\delta$ is the
> set of vertices of minimum degree, $A_2$ is the set of vertices of degree 2, and $N(S)$ is the set
> of vertices adjacent to a vertex of $S$.

```lean
theorem conjecture395a (G : SimpleGraph α) [DecidableRel G.Adj] (h : G.Connected)
    (hn : 2 < Fintype.card α) :
    let f : ℕ → ℕ := fun d => (Finset.univ.filter fun v => G.degree v = d).card
    let M := Finset.univ.filter fun v => ∀ u, f (G.degree u) ≤ f (G.degree v) ∧
      (f (G.degree u) = f (G.degree v) → G.degree v ≤ G.degree u)
    let Ad := Finset.univ.filter fun v => G.degree v = G.minDegree
    let A2 := Finset.univ.filter fun v => G.degree v = 2
    let N : Finset α → Finset α := fun S => Finset.univ.filter fun v => ∃ u ∈ S, G.Adj u v
    (G.kDominationNumber 2 : ℝ) ≤
      M.card + (G.induce (↑Adᶜ : Set α)).matchingNumber +
        (G.induce (↑(N A2) : Set α)).matchingNumber
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture395a.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture395a.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture395a.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture395a.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
