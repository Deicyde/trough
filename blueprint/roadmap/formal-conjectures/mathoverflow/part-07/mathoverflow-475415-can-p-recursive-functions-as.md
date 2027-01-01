---
declaration: theorem
origin: cited
lean: Mathoverflow475415.mathoverflow_475415, Mathoverflow475415.mathoverflow_475415.variants.positive, Mathoverflow475415.mathoverflow_475415.variants.differentially_algebraic
statement: formalized
---

# Mathoverflow 475415: Can P-recursive functions assume only prime values?

> A function $f : \{0, 1, \dots\} \to \mathbb{R}$ is P-recursive if it satisfies
>
> $$P_d(n) f(n + d) + P_{d-1}(n) f(n + d - 1) + \cdots + P_0(n) f(n) = 0, \qquad n \ge 0,$$
>
> where each $P_i \in \mathbb{R}[n]$ and $P_d \ne 0$.
> Richard Stanley asks whether every unbounded integer-valued P-recursive function takes a
> composite value for infinitely many $n$. A second question asks the same for integer sequences
> whose ordinary generating function satisfies an algebraic differential equation.
>
> Since the sequences are integer-valued, we regard $f(n)$ as composite when $|f(n)|$ is composite.
> Restricting to positive composite values would make $f(n) = -(n + 2)$ a trivial counterexample.
> A variant restricts to positive-valued sequences.
>
> *References:*
> - [mathoverflow/475415](https://mathoverflow.net/questions/475415).
> - Asked by [*Richard Stanley*](https://mathoverflow.net/users/2807/richard-stanley).

*Quoted from [FormalConjectures/Mathoverflow/475415.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/475415.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 3 open.

## `Mathoverflow475415.mathoverflow_475415`

Open: stated without proof.

> Does every unbounded integer-valued P-recursive function take a value whose absolute value
> is composite for infinitely many indices?

```lean
theorem mathoverflow_475415 :
    ∀ f : ℕ → ℤ, IsPRecursive f → IsUnbounded f →
      {n : ℕ | (f n).natAbs.Composite}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/475415.lean, line 67](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/475415.lean#L67).

## `Mathoverflow475415.mathoverflow_475415.variants.positive`

Open: stated without proof.

> Does every unbounded positive-valued P-recursive function take composite values for
> infinitely many indices?

```lean
theorem mathoverflow_475415.variants.positive :
    ∀ f : ℕ → ℤ, (∀ n, 0 < f n) → IsPRecursive f → IsUnbounded f →
      {n : ℕ | (f n).natAbs.Composite}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/475415.lean, line 75](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/475415.lean#L75).

## `Mathoverflow475415.mathoverflow_475415.variants.differentially_algebraic`

Open: stated without proof.

> Does every unbounded integer sequence with a differentially algebraic ordinary generating
> function take a value whose absolute value is composite for infinitely many indices?

```lean
theorem mathoverflow_475415.variants.differentially_algebraic :
    ∀ f : ℕ → ℤ, IsDifferentiallyAlgebraic f → IsUnbounded f →
      {n : ℕ | (f n).natAbs.Composite}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/475415.lean, line 83](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/475415.lean#L83).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/475415.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/475415.lean)
- [mathoverflow/475415](https://mathoverflow.net/questions/475415)
