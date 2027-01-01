---
declaration: theorem
origin: cited
lean: Mathoverflow370047.mathoverflow_370047
statement: formalized
---

# Mathoverflow 370047

> Let $\sigma(x)$ denote the sum of the positive divisors of $x$. Does the equation
> $\sigma(\sigma(x^2))=2x\sigma(x)$ have any odd positive integer solutions? The author
> conjectures that it does not. The question arose from considerations of odd perfect numbers.
>
> *References:*
> - [mathoverflow/370047](https://mathoverflow.net/questions/370047), asked by user
>   [*Jose Arnaldo Bebita Dris*](https://mathoverflow.net/users/10365/jose-arnaldo-bebita-dris).

*Quoted from [FormalConjectures/Mathoverflow/370047.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/370047.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow370047.mathoverflow_370047`

Open: stated without proof.

> Does $\sigma(\sigma(x^2))=2x\sigma(x)$ have an odd positive integer solution?

```lean
theorem mathoverflow_370047 :
    ∃ x : ℕ, Odd x ∧ sigma 1 (sigma 1 (x ^ 2)) = 2 * x * sigma 1 x
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/370047.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/370047.lean#L40).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/370047.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/370047.lean)
- [mathoverflow/370047](https://mathoverflow.net/questions/370047)
