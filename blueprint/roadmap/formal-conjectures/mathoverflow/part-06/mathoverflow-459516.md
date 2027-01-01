---
declaration: theorem
origin: cited
lean: Mathoverflow459516.mathoverflow_459516
statement: formalized
---

# Mathoverflow 459516

> The interior of Pascal's triangle consists of the binomial coefficients
> $\binom{n}{k}$ with $2 \le k \le n - 2$. Does the set of these values contain three consecutive
> integers $m$, $m + 1$, and $m + 2$? The three values may occur anywhere in the interior; they
> need not be adjacent in the triangle.
>
> *References:*
> - [mathoverflow/459516](https://mathoverflow.net/questions/459516), asked by user
>   [*Dan*](https://mathoverflow.net/users/494920/dan).

*Quoted from [FormalConjectures/Mathoverflow/459516.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/459516.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow459516.mathoverflow_459516`

Open: stated without proof.

> Does the interior of Pascal's triangle contain three consecutive integers?

```lean
theorem mathoverflow_459516 :
    ∃ m : ℕ, m ∈ interiorPascal ∧ m + 1 ∈ interiorPascal ∧ m + 2 ∈ interiorPascal
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/459516.lean, line 43](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/459516.lean#L43).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/459516.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/459516.lean)
- [mathoverflow/459516](https://mathoverflow.net/questions/459516)
