---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture389a.conjecture389a, WrittenOnTheWallII.GraphConjecture389a.conjecture389a.variants.floor, WrittenOnTheWallII.GraphConjecture389a.conjecture389a.variants.ceil
statement: formalized
---

# Written on the Wall II - Conjecture 389a

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture389a.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture389a.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 3 open.

## `WrittenOnTheWallII.GraphConjecture389a.conjecture389a`

Open: stated without proof.

> WOWII [Conjecture 389a](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html):
>
> For a simple connected graph $G$ on $n > 2$ vertices,
>
> $$\gamma_2(G) \le |M| \, (q + |A_2|) - 1,$$
>
> where $\gamma_2(G)$ is the 2-domination number (the minimum size of a set $D$ such that every
> vertex outside $D$ has at least two neighbours in $D$), $M$ is the set of vertices whose degree
> is the smallest mode of the degree sequence, $q$ is the first quartile of the degree sequence,
> and $A_2$ is the set of vertices of degree at most two.
>
> $|M|$ is the largest multiplicity of a degree, `degreeSequenceMultiplicity G`. WOWII definition 96
> defines the first quartile as the entry $d_{n/4}$ and gives no rounding rule. This statement
> assumes that $4$ divides $n$; the variants round the index down or up.

```lean
theorem conjecture389a (G : SimpleGraph α) [DecidableRel G.Adj] (h : G.Connected)
    (hn : 2 < Fintype.card α) (h4 : 4 ∣ Fintype.card α) :
    let A2 := Finset.univ.filter fun v => G.degree v ≤ 2
    (G.kDominationNumber 2 : ℤ) ≤
      degreeSequenceMultiplicity G * (sortedDegree G (Fintype.card α / 4) + A2.card) - 1
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture389a.lean, line 55](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture389a.lean#L55).

## `WrittenOnTheWallII.GraphConjecture389a.conjecture389a.variants.floor`

Open: stated without proof.

> WOWII Conjecture 389a for every $n > 2$, with the first quartile $q = d_k$ for
> $k = \max(1, \lfloor n/4 \rfloor)$.

```lean
theorem conjecture389a.variants.floor (G : SimpleGraph α) [DecidableRel G.Adj]
    (h : G.Connected) (hn : 2 < Fintype.card α) :
    let A2 := Finset.univ.filter fun v => G.degree v ≤ 2
    (G.kDominationNumber 2 : ℤ) ≤ degreeSequenceMultiplicity G *
      (sortedDegree G (max 1 (Fintype.card α / 4)) + A2.card) - 1
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture389a.lean, line 67](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture389a.lean#L67).

## `WrittenOnTheWallII.GraphConjecture389a.conjecture389a.variants.ceil`

Open: stated without proof.

> WOWII Conjecture 389a for every $n > 2$, with the first quartile $q = d_{\lceil n/4 \rceil}$.

```lean
theorem conjecture389a.variants.ceil (G : SimpleGraph α) [DecidableRel G.Adj]
    (h : G.Connected) (hn : 2 < Fintype.card α) :
    let A2 := Finset.univ.filter fun v => G.degree v ≤ 2
    (G.kDominationNumber 2 : ℤ) ≤ degreeSequenceMultiplicity G *
      (sortedDegree G ((Fintype.card α + 3) / 4) + A2.card) - 1
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture389a.lean, line 78](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture389a.lean#L78).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture389a.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture389a.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
