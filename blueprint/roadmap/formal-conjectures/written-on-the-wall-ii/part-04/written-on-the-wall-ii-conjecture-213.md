---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture213.conjecture213, WrittenOnTheWallII.GraphConjecture213.conjecture213.variants.literal
statement: formalized
---

# Written on the Wall II - Conjecture 213

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](http://cms.dt.uh.edu/faculty/delavinae/research/wowII/)
>
> The conjecture is proved in
> [wowii-213-proof](https://github.com/jirichmel/wowii-213-proof).

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture213.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture213.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 solved.

## `WrittenOnTheWallII.GraphConjecture213.conjecture213`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-23-000036](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-23-000036).

> WOWII Conjecture 213 states: "If G is a simple connected graph with n > 1 such
> that 2 + the lower median of degree sequence of $\overline{G}$ ≤
> $\gamma_2(\overline{G})$, then G has a Hamiltonian path." The catalogue draws an
> overline (HTML `text-decoration: overline`) on the $G$ after "degree sequence of"
> and on the $G$ inside $\gamma_2(\cdot)$, and on no other $G$.
>
> Definition 31 of Written on the Wall II reads: "Let G be a graph. The complement
> graph of G, denoted $\overline{G}$, is the graph on the same vertex set such that
> u and v are adjacent in $\overline{G}$ if and only if they are not adjacent in G."
> This is `Gᶜ`.
>
> Definition 85 of Written on the Wall II reads: "A graph is said to have a
> Hamiltonian path if there exist two vertices with a path between them which
> visits each vertex of the graph exactly once." This is a walk `p` with
> `p.IsHamiltonian`. For $n > 1$ the two ends of such a walk are distinct, as
> definition 85 requires.
>
> Definition 90 of Written on the Wall II reads: "A subset of the vertices, D_2, of
> the graph is called a 2-dominating set of the graph if for every vertex v of the
> graph, either in v is D_2 or v is adjacent to 2 vertices of D_2. The 2-domination
> number of a graph is the size of a smallest 2-dominating set of the graph." (The
> catalogue writes the subscripts and italics in HTML; subscripts are written here
> with `_`.) "Adjacent to 2 vertices" is read as "adjacent to at least two
> vertices", the standard meaning; this is `IsTwoDominating`.
>
> Here $n$ is `Fintype.card V`, $\gamma_2(\overline{G})$ is
> `twoDominationNumber Gᶜ`, and the lower median of the degree sequence of
> $\overline{G}$ is `lowerMedianDegree Gᶜ` (definition 68). For odd $n$ that is the
> middle term $d_{(n+1)/2}$, not the term $d_{(n+1)/2+1}$ that the text of definition 68
> names; see `lowerMedianDegree`. The literal reading is `conjecture213.variants.literal`.

```lean
theorem conjecture213 {V : Type*} [Fintype V] [DecidableEq V]
    (G : SimpleGraph V) [DecidableRel G.Adj] (hG : G.Connected)
    (hn : 1 < Fintype.card V)
    (h : 2 + lowerMedianDegree Gᶜ ≤ twoDominationNumber Gᶜ) :
    ∃ a b : V, ∃ p : G.Walk a b, p.IsHamiltonian
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture213.lean, line 146](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture213.lean#L146).

## `WrittenOnTheWallII.GraphConjecture213.conjecture213.variants.literal`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-23-000036](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-23-000036).

> WOWII Conjecture 213 with the literal reading of definition 68: the lower median of
> the degree sequence of $\overline{G}$ is `lowerMedianDegreeLiteral Gᶜ`, which for odd
> $n$ is the term $d_{(n+1)/2+1}$ that the text of definition 68 names. Everything else
> is as in `conjecture213`. This follows from `conjecture213`, because the literal term
> is never smaller than the middle term, so the hypothesis here is the stronger one.

```lean
theorem conjecture213.variants.literal {V : Type*} [Fintype V] [DecidableEq V]
    (G : SimpleGraph V) [DecidableRel G.Adj] (hG : G.Connected)
    (hn : 1 < Fintype.card V)
    (h : 2 + lowerMedianDegreeLiteral Gᶜ ≤ twoDominationNumber Gᶜ) :
    ∃ a b : V, ∃ p : G.Walk a b, p.IsHamiltonian
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture213.lean, line 162](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture213.lean#L162).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture213.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture213.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](http://cms.dt.uh.edu/faculty/delavinae/research/wowII/)
