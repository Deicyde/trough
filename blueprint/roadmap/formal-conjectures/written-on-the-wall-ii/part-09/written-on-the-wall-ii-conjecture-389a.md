---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture389a.conjecture389a, WrittenOnTheWallII.GraphConjecture389a.conjecture389a.variants.floor, WrittenOnTheWallII.GraphConjecture389a.conjecture389a.variants.ceil
statement: formalized
---

# Written on the Wall II - Conjecture 389a

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture389a.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture389a.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 2 open and 1 solved.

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

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture389a.lean, line 55](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture389a.lean#L55).

## `WrittenOnTheWallII.GraphConjecture389a.conjecture389a.variants.floor`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000020](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000020).

> WOWII Conjecture 389a for every $n > 2$, with the first quartile $q = d_k$ for
> $k = \max(1, \lfloor n/4 \rfloor)$.
>
> This variant is false. A counterexample is the connected graph on $11$ vertices with graph6 code
> `J??FFfwt{__` and degree sequence $1, 1, 3, 3, 4, 4, 5, 5, 6, 6, 8$. Here $k = 2$, $q = d_2 = 1$,
> $|A_2| = 2$ and the largest degree multiplicity is $2$, so the right-hand side is
> $2 \cdot (1 + 2) - 1 = 5$, while $\gamma_2 = 6$. Found by Juan Oliver. A separate exhaustive
> search found no counterexample on at most $10$ vertices; see
> [issue #10188](https://github.com/google-deepmind/formal-conjectures/issues/10188).

```lean
theorem conjecture389a.variants.floor :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected → 2 < Fintype.card α →
      let A2 := Finset.univ.filter fun v => G.degree v ≤ 2
      (G.kDominationNumber 2 : ℤ) ≤ degreeSequenceMultiplicity G *
        (sortedDegree G (max 1 (Fintype.card α / 4)) + A2.card) - 1
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture389a.lean, line 76](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture389a.lean#L76).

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

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture389a.lean, line 88](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture389a.lean#L88).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture389a.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture389a.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
