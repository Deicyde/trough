---
declaration: theorem
origin: cited
lean: Mathoverflow421739.mathoverflow_421739
statement: formalized
---

# Mathoverflow 421739: Primes formed by concatenating an even integer and its successor

> For a nonnegative integer $x$, concatenate the decimal representations of $x$ and $x+1$. For
> example, $2$ gives $23$ and $10$ gives $1011$. The question asks whether infinitely many primes
> arise in this way when $x$ is even.
>
> *References:*
> - [mathoverflow/421739](https://mathoverflow.net/questions/421739).
> - Asked by [*Seven9*](https://mathoverflow.net/users/78173/seven9).

*Quoted from [FormalConjectures/Mathoverflow/421739.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/421739.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow421739.mathoverflow_421739`

Open: stated without proof.

> Are there infinitely many primes obtained by concatenating an even nonnegative integer
> $x$ with $x+1$ in decimal notation?

```lean
theorem mathoverflow_421739 :
    {p : ℕ | p.Prime ∧ ∃ x : ℕ, Even x ∧ concatSuccessor x = p}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/421739.lean, line 44](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/421739.lean#L44).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/421739.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/421739.lean)
- [mathoverflow/421739](https://mathoverflow.net/questions/421739)
