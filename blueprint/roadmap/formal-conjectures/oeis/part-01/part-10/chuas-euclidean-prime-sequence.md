---
declaration: theorem
origin: cited
lean: OeisA167604.conjecture
statement: formalized
---

# Chua's Euclidean prime sequence

> For a product $n$ of the preceding terms, Chua's sequence chooses the least
> prime dividing $d + n / d$ for some divisor $d$ of $n$. The open question is
> whether every prime occurs.
>
> *References:*
> - [OEIS A167604](https://oeis.org/A167604)
> - Andrew R. Booker,
>   [A variant of the Euclid--Mullin sequence containing every prime](https://arxiv.org/abs/1605.08929)

*Quoted from [FormalConjectures/OEIS/167604.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/167604.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 4 test statements, counted here but not shown.

## `OeisA167604.conjecture`

Open: stated without proof.

> Does Chua's sequence contain every prime?

```lean
theorem conjecture :
    ∀ p : ℕ, p.Prime → ∃ n ≥ 1, a n = p
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/167604.lean, line 75](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/167604.lean#L75).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/167604.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/167604.lean)
- [OEIS A167604](https://oeis.org/A167604)
