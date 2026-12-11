---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture392b.conjecture392b
statement: formalized
---

# Written on the Wall II - Conjecture 392b

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (last updated 2 December 2026) lists this conjecture as open. Tomás Correia's formal
> proof is registered on Palomar (PALOMAR-2026-11-28-000048).

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture392b.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture392b.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture392b.conjecture392b`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000048](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000048).

> WOWII [Conjecture 392b](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html):
>
> For a simple connected graph $G$ on $n > 2$ vertices,
>
> $$\gamma_2(G) \le \mu(G[V - A_d]) + |A_d| + |\{v : |N(v) \cap A_2| = 1\}|,$$
>
> where $\gamma_2(G)$ is the 2-domination number (the minimum size of a set $D$ such that every
> vertex outside $D$ has at least two neighbours in $D$),
> $\mu(H)$ is the matching number of $H$, $A_d$ is the set of
> vertices of minimum degree and $A_2$ is the set of vertices of degree two.
>
> The bound holds: Tomás Correia gave a formal proof.

```lean
theorem conjecture392b (G : SimpleGraph α) [DecidableRel G.Adj] (h : G.Connected)
    (hn : 2 < Fintype.card α) :
    let Ad := Finset.univ.filter fun v => G.degree v = G.minDegree
    let A2 := Finset.univ.filter fun v => G.degree v = 2
    let X := Finset.univ.filter fun v => (G.neighborFinset v ∩ A2).card = 1
    (G.kDominationNumber 2 : ℝ) ≤
      (G.induce (↑Adᶜ : Set α)).matchingNumber + Ad.card + X.card
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture392b.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture392b.lean#L53).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture392b.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture392b.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
