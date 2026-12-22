---
declaration: lemma
origin: cited
lean: chapter45.ramsey_exists
statement: formalized
proof: formalized
---

# Ramsey's theorem

For all integers $m, n \ge 2$, there exists $N$ such that every $2$-coloring of the edges of $K_N$ contains a monochromatic $K_m$ in the first color or a monochromatic $K_n$ in the second color. Moreover, $R(m, n) = R(n, m)$, $R(m, 2) = m$, and $R(m, n) \le R(m - 1, n) + R(m, n - 1) \le \binom{m + n - 2}{m - 1}$.

## Depends on

Its statement uses no other node of the blueprint.

## Proof

By induction on $m + n$. The base cases $R(m, 2) = m$ and $R(2, n) = n$ are immediate. For $m, n \ge 3$ and $N = R(m - 1, n) + R(m, n - 1)$, fix a vertex $v_0$; by the pigeon-hole principle, $v_0$ has either at least $R(m - 1, n)$ edges of color $0$ or at least $R(m, n - 1)$ edges of color $1$, and the induction hypothesis on that neighborhood produces the desired monochromatic clique.

## Lean

Formalized as [`chapter45.ramsey_exists`](https://mo271.github.io/FormalBook/docs/find/#doc/chapter45.ramsey_exists).

## Sources

- [Formal Book blueprint: chapter/chapter45.tex, line 18](https://github.com/mo271/FormalBook/blob/4e276c1f93ff74fa6e35b9da2295be12c5ecd9c8/blueprint/src/chapter/chapter45.tex#L18)
