---
declaration: theorem
origin: cited
lean: OeisA7377.greatest_exponent
statement: formalized
---

# Powers of two with no decimal zero

> The sequence lists the nonnegative exponents $k$ for which the decimal expansion of $2^k$
> contains no zero. It starts with $0$ because $2^0 = 1$.
>
> *References:*
> - [A007377](https://oeis.org/A007377)

*Quoted from [FormalConjectures/OEIS/7377.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/7377.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 10 test statements, counted here but not shown.

## `OeisA7377.greatest_exponent`

Open: stated without proof.

> "It is an open problem of long standing to show that 86 is the last term."

```lean
theorem greatest_exponent : IsGreatest {k : ℕ | A k} 86
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/7377.lean, line 72](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/7377.lean#L72).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/7377.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/7377.lean)
- [A007377](https://oeis.org/A007377)
