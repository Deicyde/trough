---
declaration: theorem
origin: cited
lean: OeisA7908.infinitely_many_primes
statement: formalized
---

# Decimal concatenations of consecutive positive integers

> For $n\ge 1$, the term $a(n)$ is the decimal concatenation of $1,2,\ldots,n$ in order.
> The sequence begins $1,12,123,1234,12345,\ldots$. We set $a(0)=0$ for the empty prefix.
>
> *References:*
> - [A007908](https://oeis.org/A007908)
> - R. K. Guy, *Unsolved Problems in Number Theory*, 3rd ed., Section A3, p. 15.

*Quoted from [FormalConjectures/OEIS/7908.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/7908.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 9 test statements and 1 API statement, counted here but not shown.

## `OeisA7908.infinitely_many_primes`

Open: stated without proof.

> "Charles Nicol and John Selfridge ask if there are infinitely many primes in this sequence -
> see the Guy reference."
> — [A007908](https://oeis.org/A007908).

```lean
theorem infinitely_many_primes :
    {p : ℕ | p.Prime ∧ ∃ n ≥ 1, a n = p}.Infinite
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/7908.lean, line 85](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/7908.lean#L85).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/7908.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/7908.lean)
- [A007908](https://oeis.org/A007908)
