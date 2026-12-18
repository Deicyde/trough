---
declaration: theorem
origin: cited
lean: Arxiv.«1003.1454».base_sequence_conjecture
statement: formalized
---

# The base sequence conjecture

> Base sequences of lengths $m,n$ are four sign sequences of lengths $m,m,n,n$ whose
> aperiodic autocorrelations sum to zero at each nonzero lag. The base sequence conjecture
> asserts that such a quadruple exists for $m=n+1$ and every $n\ge 0$.
>
> *References:*
> * D. Ž. Đoković, [On the base sequence conjecture](https://arxiv.org/abs/1003.1454),
>   Section 1, equation (1.1).
> * X. Wang and J. Zhu, [On Base, Normal and Near-normal Sequences](https://arxiv.org/abs/2506.20296),
>   Proposition 3.1.

*Quoted from [FormalConjectures/Arxiv/1003.1454/BaseSequences.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/1003.1454/BaseSequences.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 6 test statements and 1 API statement, counted here but not shown.

## `Arxiv.«1003.1454».base_sequence_conjecture`

Open: stated without proof.

> For every $n\ge 0$ there are base sequences of lengths $n+1,n$.

```lean
theorem base_sequence_conjecture (n : ℕ) :
    ∃ a b c d : List ℤ, IsBaseSequence n a b c d
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [94 Information and communication, circuits](../../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/Arxiv/1003.1454/BaseSequences.lean, line 90](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/1003.1454/BaseSequences.lean#L90).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/1003.1454/BaseSequences.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/1003.1454/BaseSequences.lean)
- [On the base sequence conjecture](https://arxiv.org/abs/1003.1454)
