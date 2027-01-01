---
declaration: theorem
origin: cited
lean: Erdos941.erdos_941
statement: formalized
---

# Erdős Problem 941

> *References:*
> - [erdosproblems.com/941](https://www.erdosproblems.com/941)
> - [He88] Heath-Brown, D. R., *Ternary quadratic forms and sums of three square-full numbers*.
>   (1988), 137--163.

*Quoted from [FormalConjectures/ErdosProblems/941.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/941.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/941](https://www.erdosproblems.com/941).

The file states 1 research or textbook statement: 1 solved. It also has 1 test statement, counted here but not shown.

## `Erdos941.erdos_941`

Solved: stated here without proof.

> Are all large integers the sum of at most three powerful numbers (i.e. if $p\mid n$ then
> $p^2\mid n$)?
>
> This was given in 1986 in the Oberwolfach problem book as a problem of Erdős and Ivić. It was
> proved by Heath-Brown [He88].
>
> See [1107] for the generalisation to $r$-powerful numbers with $r\geq 3$, and also [940].

```lean
theorem erdos_941 : ∀ᶠ n in atTop, IsSumOfAtMostThreePowerful n
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/941.lean, line 81](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/941.lean#L81).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/941.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/941.lean)
- [erdosproblems.com/941](https://www.erdosproblems.com/941)
