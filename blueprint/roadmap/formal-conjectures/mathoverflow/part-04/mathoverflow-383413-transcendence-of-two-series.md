---
declaration: theorem
origin: cited
lean: Mathoverflow383413.mathoverflow_383413, Mathoverflow383413.mathoverflow_383413.variants.irrational
statement: formalized
---

# Mathoverflow 383413: Transcendence of two series built from initial primes

> Let $p_n$ denote the $n$-th prime. Zhi-Wei Sun asked whether
> $\sum_{n\ge 1}1/(p_1+\cdots+p_n)$ and $\sum_{n\ge 1}1/(p_1\cdots p_n)$ are transcendental, and,
> more weakly, whether they are irrational. The irrationality of the second series is known, as
> noted in the comments, so only the irrationality of the first is included.
>
> *References:*
> - [mathoverflow/383413](https://mathoverflow.net/questions/383413).
> - Asked by [*Zhi-Wei Sun*](https://mathoverflow.net/users/124654/zhi-wei-sun).
> - [OEIS A122989](https://oeis.org/A122989).

*Quoted from [FormalConjectures/Mathoverflow/383413.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/383413.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Mathoverflow383413.mathoverflow_383413`

Open: stated without proof.

> Are both $\sum_{n\ge 1}1/(p_1+\cdots+p_n)$ and $\sum_{n\ge 1}1/(p_1\cdots p_n)$
> transcendental?

```lean
theorem mathoverflow_383413 :
    ∃ c₁ c₂ : ℝ, HasSum sumTerm c₁ ∧ HasSum prodTerm c₂ ∧
      Transcendental ℚ c₁ ∧ Transcendental ℚ c₂
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/383413.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/383413.lean#L50).

## `Mathoverflow383413.mathoverflow_383413.variants.irrational`

Open: stated without proof.

> Is $\sum_{n\ge 1}1/(p_1+\cdots+p_n)$ irrational?

```lean
theorem mathoverflow_383413.variants.irrational :
    ∃ c₁ : ℝ, HasSum sumTerm c₁ ∧ Irrational c₁
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/383413.lean, line 57](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/383413.lean#L57).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/383413.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/383413.lean)
- [mathoverflow/383413](https://mathoverflow.net/questions/383413)
