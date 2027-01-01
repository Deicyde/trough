---
declaration: theorem
origin: cited
lean: OeisA402716.clique_with_leaves
statement: formalized
---

# Minimum support of a reduced edge polynomial on connected graphs

> For each connected simple graph $G$ on $n$ vertices, reduce
> $1 - \prod_{uv \in E(G)} (1 - x_u x_v)$ using $x_i^2 = x_i$ and collect like terms.
> The sequence $a(n)$ is the minimum number of nonzero terms over all such graphs.
>
> *References:*
> - [A402716](https://oeis.org/A402716)

*Quoted from [FormalConjectures/OEIS/402716.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/402716.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 5 test statements, counted here but not shown.

## `OeisA402716.clique_with_leaves`

Open: stated without proof.

> "Conjecture: $a(n)$ is the minimum of $2^k - k - 1 + 2^{k-1} \sum_{i=1}^k (2^{l_i} - 1)$
> over all $1 \le k \le n$ and all weak compositions $l_1 + \dots + l_k = n - k$
> (achieved by a clique $K_k$ with $l_i$ leaves attached to vertex $i$; verified for $n \le 16$)."

```lean
theorem clique_with_leaves (n : ℕ) (hn : 1 ≤ n) :
    IsLeast {v : ℕ | ∃ k : ℕ, 1 ≤ k ∧ k ≤ n ∧ ∃ l : Fin k → ℕ,
      (∑ i, l i) = n - k ∧ v = 2 ^ k - k - 1 + 2 ^ (k - 1) * ∑ i, (2 ^ l i - 1)}
      (a n)
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/OEIS/402716.lean, line 84](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/402716.lean#L84).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/402716.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/402716.lean)
- [A402716](https://oeis.org/A402716)
