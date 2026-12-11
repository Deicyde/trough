---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture399b.conjecture399b
statement: formalized
---

# Written on the Wall II - Conjecture 399b

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](http://cms.dt.uh.edu/faculty/delavinae/research/wowII/)
>
> The conjecture is false: there is a counterexample on 12 vertices
> ([wowii-399b-counterexample](https://github.com/jirichmel/wowii-399b-counterexample)).

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture399b.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture399b.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture399b.conjecture399b`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-23-000032](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-23-000032).

> WOWII Conjecture 399b states: "If $G$ is a connected graph on $n > 2$ vertices,
> then $\gamma_2 \le \mathrm{WP}(\overline{G}) + \lfloor 3/\alpha(G[A_3]) \rfloor$,
> where $A_3$ is the set vertices of degree at least three."
>
> Definition 90 of Written on the Wall II reads: "A subset of the vertices, D_2, of
> the graph is called a 2-dominating set of the graph if for every vertex v of the
> graph, either in v is D_2 or v is adjacent to 2 vertices of D_2. The 2-domination
> number of a graph is the size of a smallest 2-dominating set of the graph." (The
> catalogue writes the subscripts and italics in HTML; subscripts are written here
> with `_`.) "Adjacent to 2 vertices" is read as "adjacent to at least two
> vertices", the standard meaning; this is `IsTwoDominating`.
>
> Here $\gamma_2$ is `twoDominationNumber G`, $\mathrm{WP}(\overline{G})$ is
> `welshPowellComplement G`, $A_3$ is `degreeAtLeastThree G`, and
> $\alpha(G[A_3])$ is the independence number of the induced subgraph; `/` on `ℕ`
> is floor division. When $A_3$ is empty, $\alpha(G[A_3]) = 0$ and the source's
> right side $3/0$ is undefined, so the statement assumes that $A_3$ is nonempty.
> This hypothesis only weakens the conjecture, so its negation, stated here, is
> the stronger claim.

```lean
theorem conjecture399b : ¬ ∀ (V : Type) [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) [DecidableRel G.Adj],
      G.Connected → 2 < Fintype.card V → (degreeAtLeastThree G).Nonempty →
        twoDominationNumber G ≤
          welshPowellComplement G +
            3 / (G.induce (degreeAtLeastThree G : Set V)).indepNum
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture399b.lean, line 101](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture399b.lean#L101).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture399b.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture399b.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](http://cms.dt.uh.edu/faculty/delavinae/research/wowII/)
