---
declaration: theorem
origin: cited
lean: OeisA104320.conjecture
statement: formalized
---

# Number of zeros in ternary representation of $2^n$

> *References:*
> - [A104320](https://oeis.org/A104320)

*Quoted from [FormalConjectures/OEIS/104320.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/104320.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 5 test statements, counted here but not shown.

## `OeisA104320.conjecture`

Open: stated without proof.

> Conjecture from N. J. A. Sloane: $a(n) > 0$ for $n > 15$.

```lean
theorem conjecture : ∀ n : ℕ, 15 < n → a n > 0
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/104320.lean, line 59](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/104320.lean#L59).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/104320.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/104320.lean)
- [A104320](https://oeis.org/A104320)
