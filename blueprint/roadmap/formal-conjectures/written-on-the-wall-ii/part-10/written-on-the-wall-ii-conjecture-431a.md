---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture431a.conjecture431a, WrittenOnTheWallII.GraphConjecture431a.conjecture431a.variants.min_value
statement: formalized
---

# Written on the Wall II - Conjecture 431a

> *References:*
> - [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](http://cms.dt.uh.edu/faculty/delavinae/research/wowII/)
> - [S. Dubey, Codex Worklog (2026)](https://gist.github.com/siddhantdubey/22f22a7a23db5174ee59e32eaa8724aa)
>   gives the first public counterexample: $K_{5,5,5}$ with one pendant vertex.
> - [AI Village, Graffiti verification worklog, §7ay (2026)](https://gitlab.com/ai-village-agents/village/graffiti-verification)
>   shows that `I?bnVrwyW` is the unique counterexample of minimum order under the frequency
>   reading described below.
> - [A. Manrique de Lara Martín, On Graffiti.pc Conjectures 431a, 431b and 431c (2026)](https://doi.org/10.5281/zenodo.24558425)
>   bounds the residue of an infinite family of counterexamples and formalizes the disproof.
>
> The conjecture is false. The source writes $|T_{\min}(G)|$, where $T_{\min}(G)$ is the smallest
> number of triangles that contain a vertex. This can be read in two ways.
>
> - Frequency reading: the number of vertices that attain $T_{\min}(G)$. Under this reading the
>   graph with graph6 code `I?bnVrwyW` is the unique smallest counterexample up to isomorphism:
>   no connected graph on at most nine vertices violates the bound, and it is the only one on
>   ten vertices that does.
> - Minimum-value reading: the value $T_{\min}(G)$ itself. Under this reading the bound already
>   fails on six vertices; see `conjecture431a.variants.min_value`.
>
> The graph `I?bnVrwyW` has ten vertices and the adjacency lists
>
> `0: 4 5 6 7 8 9`, `1: 5 6 7 8 9`, `2: 5 6 7 8 9`, `3: 7 8`, `4: 0 5 6 7 8 9`,
> `5: 0 1 2 4`, `6: 0 1 2 4`, `7: 0 1 2 3 4 9`, `8: 0 1 2 3 4 9`, `9: 0 1 2 4 7 8`.
>
> Vertex `3` is the only vertex of degree two, so $N(D) = \{7, 8\}$. No vertex outside
> $\{7, 8\}$ has exactly one neighbor in it, so $\mathrm{peN}(N(D)) = 0$. The residue is two.
> Vertex `3` is the only vertex that lies in no triangle, so $|T_{\min}(G)| = 1$ under the
> frequency reading. The independent domination number is four, for example with
> $\{0, 1, 2, 3\}$. The claimed inequality therefore becomes $4 \le 2 + 0 + 1$.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture431a.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture431a.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 solved.

## `WrittenOnTheWallII.GraphConjecture431a.conjecture431a`

Solved: stated here without proof.

> WOWII [Conjecture 431a](http://cms.dt.uh.edu/faculty/delavinae/research/wowII/)
> states that every connected graph $G$ on $n > 3$ vertices satisfies
> $i(G) \le \mathrm{residue}(G) + \mathrm{peN}(N(D)) + |T_{\min}(G)|$,
> where $D$ is the set of vertices of degree two of $G$.
>
> Here $i(G)$ is the independent domination number and $\mathrm{residue}(G)$ is the
> Havel-Hakimi residue. $N(S)$ is the set of vertices adjacent to at least one vertex of
> $S$, and $\mathrm{peN}(S)$ is the number of vertices outside $S$ with exactly one neighbor
> in $S$. $T(v)$ is the number of triangles that contain $v$, and $T_{\min}(G)$ is the
> smallest value of $T(v)$.
>
> The source defines $T_{\min}$ as a number. We read $|T_{\min}(G)|$ as the number of
> vertices $v$ with $T(v) = T_{\min}(G)$ (the frequency reading). The variant
> `conjecture431a.variants.min_value` uses the value $T_{\min}(G)$ itself.
>
> The conjecture is false. The graph `I?bnVrwyW` gives $4 \le 2 + 0 + 1$. Under this reading it
> is the unique smallest counterexample up to isomorphism.

```lean
theorem conjecture431a :
    ¬ ∀ (V : Type) [Fintype V] [DecidableEq V] [Nonempty V]
      (G : SimpleGraph V) [DecidableRel G.Adj],
      G.Connected → 3 < Fintype.card V →
        G.indepDominationNumber ≤
          residue G + privateExternalNeighborCount G (setNeighborhood G (degreeTwoVertices G)) +
            freqMinTriangles G
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture431a.lean, line 110](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture431a.lean#L110).

## `WrittenOnTheWallII.GraphConjecture431a.conjecture431a.variants.min_value`

Solved: stated here without proof.

> WOWII Conjecture 431a with $|T_{\min}(G)|$ read as the value $T_{\min}(G)$, the smallest
> number of triangles that contain a vertex:
> $i(G) \le \mathrm{residue}(G) + \mathrm{peN}(N(D)) + T_{\min}(G)$.
>
> This reading already fails on six vertices. Attach a pendant vertex to a vertex of the
> part of size three of $K_{2,3}$. The result has $i(G) = 3$, but the bound is $2 + 0 + 0$.
> The graph `I?bnVrwyW` also refutes this reading, with $4 \le 2 + 0 + 0$.

```lean
theorem conjecture431a.variants.min_value :
    ¬ ∀ (V : Type) [Fintype V] [DecidableEq V] [Nonempty V]
      (G : SimpleGraph V) [DecidableRel G.Adj],
      G.Connected → 3 < Fintype.card V →
        G.indepDominationNumber ≤
          residue G + privateExternalNeighborCount G (setNeighborhood G (degreeTwoVertices G)) +
            minTrianglesAtVertex G
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture431a.lean, line 129](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture431a.lean#L129).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture431a.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture431a.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](http://cms.dt.uh.edu/faculty/delavinae/research/wowII/)
