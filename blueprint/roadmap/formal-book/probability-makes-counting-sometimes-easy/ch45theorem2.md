---
declaration: theorem
origin: cited
lean: chapter45.ramsey_geq_two_pow_half
statement: formalized
proof: formalized
---

# ch45theorem2

For all $k \ge 2$, the diagonal Ramsey number satisfies $R(k, k) \ge 2^{k/2}$ (with strict inequality $R(k, k) > 2^{k/2}$ for $k \ge 3$).

## Depends on

- [ch45theorem1](ch45theorem1.md)
- [Ramsey's theorem](ch45ramsey.md)

## Proof

For $k = 2$, $R(2, 2) = 2 = 2^{2/2}$. For $k \ge 3$ and $N \le 2^{k/2}$ (i.e. $N^2 \le 2^k$), consider the family $\mathcal{F}$ of edge sets of all $k$-cliques in $K_N$. Each member of $\mathcal{F}$ has size $d = \binom{k}{2} \ge 3$, and $|\mathcal{F}| \le \binom{N}{k} \le \frac{N^k}{k!} \le 2^{\binom{k}{2} - 1}$ since $2^{k + 2} \le (k!)^2$ for $k \ge 3$. Applying Theorem [ch45theorem1](ch45theorem1.md) yields a $2$-coloring of $E(K_N)$ with no monochromatic $K_k$, so $R(k, k) > 2^{k/2}$.

## Lean

Formalized as [`chapter45.ramsey_geq_two_pow_half`](https://mo271.github.io/FormalBook/docs/find/#doc/chapter45.ramsey_geq_two_pow_half).

## Sources

- [Formal Book blueprint: chapter/chapter45.tex, line 36](https://github.com/mo271/FormalBook/blob/4e276c1f93ff74fa6e35b9da2295be12c5ecd9c8/blueprint/src/chapter/chapter45.tex#L36)
