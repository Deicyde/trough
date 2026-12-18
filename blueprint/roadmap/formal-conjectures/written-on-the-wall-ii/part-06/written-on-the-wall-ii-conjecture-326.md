---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture326.conjecture326
statement: formalized
---

# Written on the Wall II - Conjecture 326

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 9 December 2026) lists this conjecture as open, with a proof submitted on 26
> November 2026 that has not been reviewed.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture326.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture326.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture326.conjecture326`

Solved: stated here without proof.

> WOWII [Conjecture 326](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html):
>
> Let $G$ be a simple connected graph on $n > 1$ vertices, and let $S$ be the set of vertices of
> degree 2. If
>
> $$3 \mu(G) \le |E(G[S])|,$$
>
> then $G$ is well totally dominated. Here $\mu(G)$ is the matching number, and $G$ is well totally
> dominated if all its minimal total dominating sets have the same size.
>
> The hypothesis holds only for the triangle $K_3$. Every component $K$ of $H = G[S]$ is a path
> or a cycle, so $|E(K)| \le 3\mu(K)$, with equality only for isolated vertices and triangles.
> Hence $|E(H)| \le 3\mu(H) \le 3\mu(G)$, and the hypothesis forces equality. As $\mu(G) \ge 1$,
> $H$ contains a triangle whose vertices have degree $2$ in $G$, so $G = K_3$. All minimal total
> dominating sets of $K_3$ have size $2$.

```lean
theorem conjecture326 (G : SimpleGraph α) [DecidableRel G.Adj] (h : G.Connected)
    (hn : 1 < Fintype.card α)
    (hG : 3 * G.matchingNumber ≤
      ((internalEdges G (Finset.univ.filter fun v => G.degree v = 2)).card : ℝ)) :
    IsWellTotallyDominated G
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture326.lean, line 54](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture326.lean#L54).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture326.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture326.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
