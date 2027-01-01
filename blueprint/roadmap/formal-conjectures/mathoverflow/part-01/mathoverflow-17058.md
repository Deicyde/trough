---
declaration: theorem
origin: cited
lean: Mathoverflow17058.mathoverflow_17058
statement: formalized
---

# Mathoverflow 17058

> Which entries of Pascal's triangle are factorials? Apart from the trivial entries on the
> diagonals $k = 0, 1, n-1, n$, the only known solutions of $\binom{n}{k} = m!$ are
> $\binom{4}{2} = 3!$, $\binom{10}{3} = \binom{10}{7} = 5!$ and
> $\binom{16}{2} = \binom{16}{14} = 5!$.
>
> Nair and Shorey showed that, assuming Baker's explicit $abc$ conjecture, there are no others.
> This is a special case of the problem of writing a factorial as a nontrivial product of
> factorials, which is Erdős Problem 373.
>
> *References:*
> - [mathoverflow/17058](https://mathoverflow.net/questions/17058), asked by user
>   [*Rob Gross*](https://mathoverflow.net/users/4377/rob-gross).
> - [OEIS A003135](https://oeis.org/A003135)

*Quoted from [FormalConjectures/Mathoverflow/17058.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/17058.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow17058.mathoverflow_17058`

Open: stated without proof.

> If $2 \le k \le n - 2$ and $\binom{n}{k} = m!$, must this be one of the five known
> solutions?

```lean
theorem mathoverflow_17058 :
    ∀ n k m : ℕ, 2 ≤ k → k + 2 ≤ n → Nat.choose n k = m ! →
      (n = 4 ∧ k = 2) ∨ (n = 10 ∧ (k = 3 ∨ k = 7)) ∨ (n = 16 ∧ (k = 2 ∨ k = 14))
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/17058.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/17058.lean#L52).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/17058.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/17058.lean)
- [mathoverflow/17058](https://mathoverflow.net/questions/17058)
