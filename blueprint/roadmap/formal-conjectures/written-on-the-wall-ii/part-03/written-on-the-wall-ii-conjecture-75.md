---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture75.conjecture75
statement: formalized
---

# Written on the Wall II - Conjecture 75

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 13 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture75.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture75.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture75.conjecture75`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000245&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000245&version=1).

> WOWII [Conjecture 75](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$,
>
> $$\mathrm{tree}(G) \ge \frac{b(G)}{\lfloor \deg_{\mathrm{avg}}(G) \rfloor},$$
>
> where $\mathrm{tree}(G)$ is the order of a largest induced tree, $b(G)$ is the order of a largest
> induced bipartite subgraph, and $\deg_{\mathrm{avg}}(G)$ is the average degree. The statement
> assumes at least two vertices, so that $\lfloor \deg_{\mathrm{avg}}(G) \rfloor \ge 1$.
>
> The claim is false. Take the vertices $0, \dots, 22$ and join each vertex $v \ge 6$ to two
> consecutive vertices of $0, \dots, 5$: $6, 7$ to $0, 1$; $8, \dots, 11$ to $1, 2$; $12, \dots, 16$
> to $2, 3$; $17, \dots, 20$ to $3, 4$; and $21, 22$ to $4, 5$. The graph is bipartite, so $b = 23$.
> It has $34$ edges, so $\lfloor \deg_{\mathrm{avg}} \rfloor = \lfloor 68/23 \rfloor = 2$ and the
> right side is $23/2$. An induced tree with no vertex among $0, \dots, 5$ is a single vertex, since
> the other vertices are pairwise non-adjacent. Otherwise the vertices of $0, \dots, 5$ in the tree
> form an interval $i, \dots, j$, since leaving out a vertex in between disconnects the two sides. If
> both vertices of a consecutive pair are kept, at most one of their common neighbours is kept. If
> only one of them is kept, all their common neighbours can be leaves. The group just before $i$ has
> at most $2i$ vertices and the group just after $j$ at most $2(5 - j)$. So the tree has at most
> $2(j - i) + 1 + 2i + 2(5 - j) = 11$ vertices, and the path $0, 6, 1, 8, 2, 12, 3, 17, 4, 21, 5$
> attains $\mathrm{tree} = 11$.

```lean
theorem conjecture75 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] [Nontrivial α]
      (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected →
      let degAvg := (∑ v, (G.degree v : ℝ)) / Fintype.card α
      G.b / (⌊degAvg⌋ : ℝ) ≤ G.largestInducedTreeSize
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture75.lean, line 59](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture75.lean#L59).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture75.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture75.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
