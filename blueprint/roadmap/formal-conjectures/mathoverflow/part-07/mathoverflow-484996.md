---
declaration: theorem
origin: cited
lean: Mathoverflow484996.mathoverflow_484996, Mathoverflow484996.mathoverflow_484996.variants.non_liouville
statement: formalized
---

# Mathoverflow 484996

> Is there an irrational number such that, in every integer base $b\ge 2$, only two distinct
> digits occur infinitely often in its expansion? The digits that occur may depend on the base.
>
> For an irrational number, at least two distinct digits occur infinitely often in every base,
> since an eventually constant expansion represents a rational number. Thus "only two" can be read
> as exactly two.
>
> *References:*
> - [mathoverflow/484996](https://mathoverflow.net/questions/484996), asked by user
>   [*Elliot Glazer*](https://mathoverflow.net/users/109573/elliot-glazer).

*Quoted from [FormalConjectures/Mathoverflow/484996.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/484996.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Mathoverflow484996.mathoverflow_484996`

Open: stated without proof.

> Is there an irrational number such that in every integer base $b\ge 2$ exactly two distinct
> digits occur infinitely often?

```lean
theorem mathoverflow_484996 :
    ∃ x : ℝ, Irrational x ∧ ∀ b : ℕ, 2 ≤ b → (recurrentDigits b x).ncard = 2
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/484996.lean, line 47](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/484996.lean#L47).

## `Mathoverflow484996.mathoverflow_484996.variants.non_liouville`

Open: stated without proof.

> Is there a non-Liouville irrational number such that in base $3$ and in base $4$ exactly two
> distinct digits occur infinitely often?

```lean
theorem mathoverflow_484996.variants.non_liouville :
    ∃ x : ℝ, Irrational x ∧ ¬ Liouville x ∧
      (recurrentDigits 3 x).ncard = 2 ∧ (recurrentDigits 4 x).ncard = 2
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/484996.lean, line 54](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/484996.lean#L54).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/484996.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/484996.lean)
- [mathoverflow/484996](https://mathoverflow.net/questions/484996)
