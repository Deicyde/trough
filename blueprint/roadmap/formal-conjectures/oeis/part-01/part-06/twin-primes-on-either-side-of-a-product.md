---
declaration: theorem
origin: cited
lean: OeisA91182.product_between_twin_primes
statement: formalized
---

# Twin primes on either side of a product

> For $n \ge 1$, count the ways to write $n=x+y$ with $x \ge y > 0$ such that
> $xy-1$ and $xy+1$ are both prime. Equal summands are allowed.
>
> *References:*
> - [A091182](https://oeis.org/A091182)
> - [A090695](https://oeis.org/A090695)

*Quoted from [FormalConjectures/OEIS/91182.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/91182.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 9 test statements and 1 API statement, counted here but not shown.

## `OeisA91182.product_between_twin_primes`

Open: stated without proof.

> "Conjecture: a(n) > 0 for all n > 3120."

```lean
theorem product_between_twin_primes : ∀ n : ℕ, 3120 < n → 0 < a n
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/91182.lean, line 90](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/91182.lean#L90).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/91182.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/91182.lean)
- [A091182](https://oeis.org/A091182)
