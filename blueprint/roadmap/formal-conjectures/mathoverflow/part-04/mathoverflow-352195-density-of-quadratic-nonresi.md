---
declaration: theorem
origin: cited
lean: Mathoverflow352195.mathoverflow_352195
statement: formalized
---

# Mathoverflow 352195: Density of quadratic nonresidues modulo the corresponding prime

> Let $p_n$ be the $n$-th prime, with $p_1=2$, and let $S$ be the set of positive integers
> $n$ such that $n$ is a quadratic nonresidue modulo $p_n$. Zhi-Wei Sun conjectured that $S$
> has asymptotic density $1/2$.
>
> *References:*
> - [mathoverflow/352195](https://mathoverflow.net/questions/352195).
> - Asked by [*Zhi-Wei Sun*](https://mathoverflow.net/users/124654/zhi-wei-sun).
> - [OEIS A332021](https://oeis.org/A332021).
> - [OEIS A332020](https://oeis.org/A332020).

*Quoted from [FormalConjectures/Mathoverflow/352195.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/352195.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow352195.mathoverflow_352195`

Open: stated without proof.

> The set of positive integers $n$ that are quadratic nonresidues modulo the $n$-th prime
> has asymptotic density $1/2$. Here `Nat.nth Nat.Prime` is indexed from zero.

```lean
theorem mathoverflow_352195 :
    Filter.Tendsto
      (fun N : ℕ =>
        ({n : ℕ | 0 < n ∧ n ≤ N ∧
          ¬ IsSquare (n : ZMod (Nat.nth Nat.Prime (n - 1)))}.ncard : ℝ) / N)
      Filter.atTop (nhds (1 / 2))
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/352195.lean, line 42](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/352195.lean#L42).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/352195.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/352195.lean)
- [mathoverflow/352195](https://mathoverflow.net/questions/352195)
