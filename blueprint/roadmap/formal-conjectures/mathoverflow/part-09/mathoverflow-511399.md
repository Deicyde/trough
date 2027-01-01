---
declaration: theorem
origin: cited
lean: Mathoverflow511399.mathoverflow_511399
statement: formalized
---

# Mathoverflow 511399

> Is there a triple $a_1, a_2, a_3$ of distinct positive integers such that
> $(a_1 x + 1)(a_2 x + 1)(a_3 x + 1)$ is a perfect square for at least six positive integers $x$?
> Triples for which the product is a square for five positive integers are known, for example
> $(1, 55, 276)$. This is Problem 1.5 of Andrej Dujella's list of open problems in
> [Diophantine m-tuples](https://web.math.pmf.unizg.hr/~duje/pdf/open2.pdf).
>
> *References:*
> - [mathoverflow/511399](https://mathoverflow.net/questions/511399), asked by user
>   [*duje*](https://mathoverflow.net/users/21337/duje).

*Quoted from [FormalConjectures/Mathoverflow/511399.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/511399.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow511399.mathoverflow_511399`

Open: stated without proof.

> Is there a triple of distinct positive integers $a_1 < a_2 < a_3$ such that
> $(a_1 x + 1)(a_2 x + 1)(a_3 x + 1)$ is a square for at least six positive integers $x$?

```lean
theorem mathoverflow_511399 :
    ∃ a₁ a₂ a₃ : ℕ, 0 < a₁ ∧ a₁ < a₂ ∧ a₂ < a₃ ∧
      ∃ S : Finset ℕ, S.card = 6 ∧
        ∀ x ∈ S, 0 < x ∧ IsSquare ((a₁ * x + 1) * (a₂ * x + 1) * (a₃ * x + 1))
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/511399.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/511399.lean#L41).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/511399.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/511399.lean)
- [mathoverflow/511399](https://mathoverflow.net/questions/511399)
