---
declaration: theorem
origin: cited
lean: OeisA402556.infinitely_many_solution_sums
statement: formalized
---

# Solution sums in the Sum and Product puzzle with lower bound three

> Alice chooses two integers $3 \le x \le y$, tells Sam their sum and Polly their product.
> Sam says "I know you don't know the numbers." Polly replies "That was true, but now I do."
> Sam replies "Now I do too." The sequence lists the sums consistent with this dialogue.
>
> *References:*
> - [A402556](https://oeis.org/A402556)

*Quoted from [FormalConjectures/OEIS/402556.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/402556.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 9 test statements and 1 API statement, counted here but not shown.

## `OeisA402556.infinitely_many_solution_sums`

Open: stated without proof.

> "The set of solutions is infinite." — First conjecture in [A402556](https://oeis.org/A402556).
>
> Sam's final statement makes each solution unique for its sum.

```lean
theorem infinitely_many_solution_sums : {s : ℕ | A s}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/402556.lean, line 104](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/402556.lean#L104).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/402556.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/402556.lean)
- [A402556](https://oeis.org/A402556)
