---
declaration: theorem
origin: cited
lean: Mathoverflow503219.mathoverflow_503219
statement: formalized
---

# Mathoverflow 503219

> Is
>
> $$\frac{1}{2^{1+it}} + \frac{1}{3^{1+it}} + \frac{1}{5^{1+it}} \neq 0$$
>
> for every real number $t$?
>
> The four exponentials conjecture implies an affirmative answer, as shown in an answer to the
> source question. This differs from the Erdős–Ingham problem in Erdős Problem 967, which asks about
> $1 + 2^{-1-it} + 3^{-1-it} + 5^{-1-it}$ and has an additional leading term.
>
> *References:*
> - [mathoverflow/503219](https://mathoverflow.net/questions/503219), asked by user
>   [*DesmondMiles*](https://mathoverflow.net/users/143053/desmondmiles).
> - [erdosproblems.com/967](https://www.erdosproblems.com/967)

*Quoted from [FormalConjectures/Mathoverflow/503219.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/503219.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow503219.mathoverflow_503219`

Open: stated without proof.

> Is $2^{-1-it} + 3^{-1-it} + 5^{-1-it}$ nonzero for every real $t$?

```lean
theorem mathoverflow_503219 :
    ∀ t : ℝ, 1 / (2 : ℂ) ^ (1 + t * Complex.I : ℂ) +
      1 / (3 : ℂ) ^ (1 + t * Complex.I : ℂ) +
      1 / (5 : ℂ) ^ (1 + t * Complex.I : ℂ) ≠ 0
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [30 Functions of a complex variable](../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/Mathoverflow/503219.lean, line 43](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/503219.lean#L43).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/503219.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/503219.lean)
- [mathoverflow/503219](https://mathoverflow.net/questions/503219)
