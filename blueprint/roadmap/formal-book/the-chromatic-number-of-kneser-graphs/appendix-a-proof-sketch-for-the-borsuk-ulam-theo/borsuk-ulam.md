---
declaration: theorem
origin: cited
lean: borsuk_ulam
statement: formalized
proof: formalized
---

# borsuk_ulam

For every continuous map $f : S^d \to \mathbb{R}^d$ from $d$-sphere to $d$-space, there are antipodal points $x^*$, $-x^*$ that are mapped to the same point $f(x^*) = f(-x^*)$.

## Depends on

Its statement uses no other node of the blueprint.

## Proof

The case $d = 0$ is immediate since $\mathbb{R}^0$ has a single point. For $d \ge 1$, suppose for contradiction that the continuous odd map $g(x) = f(x) - f(-x)$ has no zero on $S^d$. Pulling $g$ back to the compact $\ell^1$-unit sphere $K = \{v \in \mathbb{R}^{d+1} : \|v\|_1 = 1\}$ via radial projection $v \mapsto v / \|v\|_2$ yields a continuous odd map $h : K \to \mathbb{R}^d$ with minimum $\ell^\infty$-norm $\delta > 0$. By uniform continuity on $K$, choose a grid resolution $m + 1$ so that any two vertices of a simplex in the reflected Kuhn triangulation of $(m + 1)K$ scale to points of $K$ whose $h$-images differ by less than $\delta$ in $\ell^\infty$-norm. Labeling each grid vertex $v$ by $\operatorname{sgn}(h(v/(m+1))_i) \cdot (i + 1)$, where $i$ is the least coordinate attaining $\|h(v/(m+1))\|_\infty$, produces an antipodal labeling into $\{\pm 1, \dots, \pm d\}$. By Ky Fan's combinatorial lemma—proved by induction on $d$ via a fixed-point-free involution on interior facets of the upper hemisphere and modulo-$2$ parity counting of positive-alternating simplices—this labeling admits a complementary edge inside some simplex (Tucker's lemma). The two endpoints of that edge differ by at least $2\delta$ in their common maximizing coordinate, contradicting uniform continuity.

## Lean

Formalized as [`borsuk_ulam`](https://mo271.github.io/FormalBook/docs/find/#doc/borsuk_ulam).

## Sources

- [Formal Book blueprint: chapter/chapter43.tex, line 83](https://github.com/mo271/FormalBook/blob/f135196bfadc453efdf79866659d66c1e75406bc/blueprint/src/chapter/chapter43.tex#L83)
