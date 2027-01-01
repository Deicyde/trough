---
declaration: theorem
origin: cited
lean: Mathoverflow510668.mathoverflow_510668
statement: formalized
---

# Mathoverflow 510668: Irrationality of the sum of absolute sine powers

> The series $\sum_{n\ge1} |\sin n|^n/n$ converges, as shown by Terry Tao using the irrationality
> of $\pi$. The question is whether its sum is irrational.
>
> *References:*
> - [mathoverflow/510668](https://mathoverflow.net/questions/510668).
> - Asked by [*Pierre-Aubry Simon*](https://mathoverflow.net/users/587858/pierre-aubry-simon).

*Quoted from [FormalConjectures/Mathoverflow/510668.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/510668.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow510668.mathoverflow_510668`

Open: stated without proof.

> Is the sum $\sum_{n\ge1} |\sin n|^n/n$ irrational? The statement uses the sum relation,
> which identifies the limit of the series.

```lean
theorem mathoverflow_510668 :
    ∀ x : ℝ,
      HasSum (fun n : ℕ => |Real.sin ((n + 1 : ℕ) : ℝ)| ^ (n + 1) / ((n + 1 : ℕ) : ℝ)) x →
        Irrational x
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [40 Sequences, series, summability](../../by-subject/part-02/40-sequences-series-summability/README.md). Declared in [FormalConjectures/Mathoverflow/510668.lean, line 38](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/510668.lean#L38).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/510668.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/510668.lean)
- [mathoverflow/510668](https://mathoverflow.net/questions/510668)
