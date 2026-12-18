---
declaration: theorem
origin: cited
lean: OeisA3022.a_29
statement: formalized
---

# Optimal Golomb rulers (OEIS A003022)

> A Golomb ruler is a finite set of integer marks for which all positive pairwise distances
> determined by distinct unordered pairs of marks are different. Its length is the distance between
> its first and last marks. OEIS A003022 records the smallest possible length of a Golomb ruler with
> a prescribed number of marks.
>
> Equivalently, after translating the first mark to zero, the marks form a Sidon subset of an
> interval from zero to the ruler's length. We extend the official offset-two sequence by setting
> the values at zero and one marks to zero.
>
> *References:*
> - [OEIS A003022](https://oeis.org/A003022)

*Quoted from [FormalConjectures/OEIS/3022.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/3022.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 7 test statements and 2 API statements, counted here but not shown.

## `OeisA3022.a_29`

Open: stated without proof.

> OEIS A003022: “Length of shortest (or optimal) Golomb ruler with n marks.”
>
> What is the exact length of an optimal Golomb ruler with $29$ marks? The OEIS table currently
> records exact values through $28$ marks.

```lean
theorem a_29 : a 29 = a_29.answer
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/3022.lean, line 178](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/3022.lean#L178).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/3022.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/3022.lean)
- [OEIS A003022](https://oeis.org/A003022)
