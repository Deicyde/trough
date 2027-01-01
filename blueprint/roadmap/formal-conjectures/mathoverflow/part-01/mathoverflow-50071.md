---
declaration: theorem
origin: cited
lean: Mathoverflow50071.mathoverflow_50071
statement: formalized
---

# Mathoverflow 50071

> Let $A$ be a nonempty finite string of decimal digits that does not start with $0$, and let $B$ be
> a nonempty finite string of decimal digits, possibly starting with $0$. Consider the numbers
> $AB, AAB, AAAB, \ldots$ obtained by prepending repeated copies of $A$ to $B$.
> Let $m(A, B)$ be the number of consecutive primes at the beginning of this list.
> For example, $m(3, 1) = 7$, since $31, 331, \ldots, 33333331$ are prime.
>
> Every value of $m$ is finite, as explained in the answers to the source question.
> Is $m$ unbounded?
>
> *References:*
> - [mathoverflow/50071](https://mathoverflow.net/questions/50071), asked by user
>   [*Dedalus*](https://mathoverflow.net/users/7607/dedalus).

*Quoted from [FormalConjectures/Mathoverflow/50071.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/50071.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow50071.mathoverflow_50071`

Open: stated without proof.

> Are there arbitrarily long initial runs of primes obtained by repeatedly prepending a fixed
> digit string to a fixed suffix?

```lean
theorem mathoverflow_50071 :
    ∀ N : ℕ, ∃ A B : List ℕ,
      A ≠ [] ∧ B ≠ [] ∧ (∀ d ∈ A, d < 10) ∧ (∀ d ∈ B, d < 10) ∧ A.head? ≠ some 0 ∧
      ∀ k : ℕ, 1 ≤ k → k ≤ N → (term A B k).Prime
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/50071.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/50071.lean#L56).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/50071.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/50071.lean)
- [mathoverflow/50071](https://mathoverflow.net/questions/50071)
