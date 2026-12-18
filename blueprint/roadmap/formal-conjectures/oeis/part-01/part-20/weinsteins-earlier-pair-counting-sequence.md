---
declaration: theorem
origin: cited
lean: OeisA399995.five_and_nine_never_occur
statement: formalized
---

# Weinstein's earlier-pair-counting sequence

> Starting with $a(1)=0$, each term counts pairs of distinct earlier positions whose values
> sum to the preceding term. Positions are counted separately even when their values agree.
> We retain the official one-based indexing and extend the sequence by $a(0)=0$.
>
> *References:*
> - [A399995](https://oeis.org/A399995)
> - [A397471](https://oeis.org/A397471)
> - [Official term table](https://oeis.org/A399995/b399995.txt)

*Quoted from [FormalConjectures/OEIS/399995.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/399995.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 15 test statements and 1 API statement, counted here but not shown.

## `OeisA399995.five_and_nine_never_occur`

Open: stated without proof.

> "Conjecture: Many numbers, beginning with 5 and 9, never occur in this sequence (see A397471)."
> — [A399995](https://oeis.org/A399995).
>
> In particular, $a(n)\ne5$ and $a(n)\ne9$ for every $n\ge1$.

```lean
theorem five_and_nine_never_occur :
    (∀ n : ℕ, 1 ≤ n → a n ≠ 5) ∧ (∀ n : ℕ, 1 ≤ n → a n ≠ 9)
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/399995.lean, line 121](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/399995.lean#L121).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/399995.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/399995.lean)
- [A399995](https://oeis.org/A399995)
