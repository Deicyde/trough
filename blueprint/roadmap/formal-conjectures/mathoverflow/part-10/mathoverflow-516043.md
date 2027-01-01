---
declaration: theorem
origin: cited
lean: Mathoverflow516043.mathoverflow_516043
statement: formalized
---

# Mathoverflow 516043

> Do there exist two finite, disjoint, nonempty sets $A,B$ of positive integers such that
>
> $$\sum_{n\in A}\frac{1}{n^{\sqrt{2}}}=\sum_{n\in B}\frac{1}{n^{\sqrt{2}}}?$$
>
> As noted in a comment on the source by Will Sawin, the existence of such sets would contradict
> Schanuel's conjecture. The question concerns only finite sums.
>
> *References:*
> - [mathoverflow/516043](https://mathoverflow.net/questions/516043), asked by user
>   [*Euro Vidal Sampaio*](https://mathoverflow.net/users/547394/euro-vidal-sampaio).

*Quoted from [FormalConjectures/Mathoverflow/516043.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/516043.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow516043.mathoverflow_516043`

Open: stated without proof.

> Are there finite, disjoint, nonempty sets $A,B$ of positive integers for which the sums of
> $n^{-\sqrt{2}}$ over $A$ and over $B$ are equal?

```lean
theorem mathoverflow_516043 :
    ∃ A B : Finset ℕ, A.Nonempty ∧ B.Nonempty ∧ Disjoint A B ∧ 0 ∉ A ∧ 0 ∉ B ∧
      (∑ n ∈ A, 1 / (n : ℝ) ^ Real.sqrt 2) = ∑ n ∈ B, 1 / (n : ℝ) ^ Real.sqrt 2
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/516043.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/516043.lean#L40).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/516043.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/516043.lean)
- [mathoverflow/516043](https://mathoverflow.net/questions/516043)
