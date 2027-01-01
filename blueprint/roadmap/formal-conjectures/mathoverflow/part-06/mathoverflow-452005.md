---
declaration: theorem
origin: cited
lean: Mathoverflow452005.mathoverflow_452005
statement: formalized
---

# Mathoverflow 452005

> A positive integer $m$ is a cyclic number if $\gcd(m,\varphi(m))=1$, where $\varphi$ is Euler's
> totient function. Equivalently, every group of order $m$ is cyclic.
> Are there infinitely many cyclic numbers of the form $2^n+1$?
>
> *References:*
> - [mathoverflow/452005](https://mathoverflow.net/questions/452005), asked by user
>   [*Z. A. K.*](https://mathoverflow.net/users/156547/z-a-k).
> - [A003277](https://oeis.org/A003277)

*Quoted from [FormalConjectures/Mathoverflow/452005.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/452005.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow452005.mathoverflow_452005`

Open: stated without proof.

> Are there infinitely many cyclic numbers of the form $2^n+1$?

```lean
theorem mathoverflow_452005 :
    {m : ℕ | (∃ n : ℕ, m = 2 ^ n + 1) ∧ Nat.Coprime m (Nat.totient m)}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Mathoverflow/452005.lean, line 39](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/452005.lean#L39).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/452005.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/452005.lean)
- [mathoverflow/452005](https://mathoverflow.net/questions/452005)
