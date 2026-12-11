---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture392f.conjecture392f
statement: formalized
---

# Written on the Wall II - Conjecture 392f

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture392f.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture392f.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `WrittenOnTheWallII.GraphConjecture392f.conjecture392f`

Open: stated without proof.

> WOWII [Conjecture 392f](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html):
>
> For a simple connected graph $G$ on $n > 2$ vertices,
>
> $$\gamma_2(G) \le \mu(G) + \mu(G[N(A_2)]) + |\{v : |N(v) \cap N(A)| = 1\}|,$$
>
> where $\gamma_2(G)$ is the 2-domination number (the minimum size of a set $D$ such that every
> vertex outside $D$ has at least two neighbours in $D$),
> $\mu(H)$ is the matching number of $H$, $N(S)$ is the set of
> vertices adjacent to a vertex of $S$, $A_2$ is the set of vertices of degree two, and $A$ is the
> set of vertices of minimum degree.

```lean
theorem conjecture392f (G : SimpleGraph α) [DecidableRel G.Adj] (h : G.Connected)
    (hn : 2 < Fintype.card α) :
    let Ad := Finset.univ.filter fun v => G.degree v = G.minDegree
    let A2 := Finset.univ.filter fun v => G.degree v = 2
    let N : Finset α → Finset α := fun S => Finset.univ.filter fun v => ∃ u ∈ S, G.Adj u v
    let X := Finset.univ.filter fun v => (G.neighborFinset v ∩ N Ad).card = 1
    (G.kDominationNumber 2 : ℝ) ≤
      G.matchingNumber + (G.induce (↑(N A2) : Set α)).matchingNumber + X.card
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture392f.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture392f.lean#L48).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture392f.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture392f.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
