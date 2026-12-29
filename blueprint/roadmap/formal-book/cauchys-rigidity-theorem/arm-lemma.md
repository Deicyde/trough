---
declaration: lemma
origin: cited
lean: Chapter14.planar_arm
statement: formalized
proof: formalized
---

# Cauchy's arm lemma

Let $q_1 \dots q_n$ and $q_1' \dots q_n'$ be strictly convex $n$-gons with $|q_i q_{i+1}| = |q_i' q_{i+1}'|$ for $1 \le i \le n - 1$, and let the interior angles at $q_2, \dots, q_{n-1}$ satisfy $\alpha_i \le \alpha_i'$. Then $|q_1 q_n| \le |q_1' q_n'|$, with equality if and only if $\alpha_i = \alpha_i'$ for all $2 \le i \le n - 1$.

## Depends on

Its statement uses no other node of the blueprint.

## Proof

The Lean proof follows Chern's proof of Schur's comparison theorem instead of the induction. Lift the edge directions of both polygons to real numbers that increase by $\pi - \alpha_i$ at each vertex. Convexity of the first polygon shows that its chord direction $\theta$ lies within $\pi$ of every edge direction, and the angle comparison gives a direction $\theta'$ for the second polygon that each of its edges makes an angle with no larger than the matching edge of the first polygon makes with $\theta$. Projecting both chords onto these directions compares their lengths; in the case of equality every projection is tight, which forces equal angles.

## Lean

Formalized as [`Chapter14.planar_arm`](https://mo271.github.io/FormalBook/docs/find/#doc/Chapter14.planar_arm).

## Sources

- [Formal Book blueprint: chapter/chapter14.tex, line 4](https://github.com/mo271/FormalBook/blob/f135196bfadc453efdf79866659d66c1e75406bc/blueprint/src/chapter/chapter14.tex#L4)
