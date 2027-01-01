---
declaration: theorem
origin: cited
lean: Mathoverflow495096.mathoverflow_495096, Mathoverflow495096.mathoverflow_495096.variants.sqrt_three
statement: formalized
---

# Mathoverflow 495096: Two conjectural series for $1/\pi$ involving Apéry numbers

> Zhi-Wei Sun proposed two conjectural series for $1/\pi$ involving the Apéry numbers
> $A_n=\sum_{k=0}^n\binom nk^2\binom{n+k}k^2$.
>
> *References:*
> - [mathoverflow/495096](https://mathoverflow.net/questions/495096).
> - Asked by [*Zhi-Wei Sun*](https://mathoverflow.net/users/124654/zhi-wei-sun).

*Quoted from [FormalConjectures/Mathoverflow/495096.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/495096.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Mathoverflow495096.mathoverflow_495096`

Open: stated without proof.

> The series
> $\sum_{k\ge0}(6\sqrt{11}(2k+1)-13)\frac{(-1)^kA_k}{(199+60\sqrt{11})^k}$
> converges to $\frac{10+3\sqrt{11}}{\pi}$.

```lean
theorem mathoverflow_495096 :
    HasSum (fun k : ℕ =>
      (6 * Real.sqrt 11 * (2 * (k : ℝ) + 1) - 13) * (-1 : ℝ) ^ k * (apery k : ℝ) /
        (199 + 60 * Real.sqrt 11) ^ k)
      ((10 + 3 * Real.sqrt 11) / Real.pi)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [33 Special functions](../../by-subject/part-02/33-special-functions/README.md). Declared in [FormalConjectures/Mathoverflow/495096.lean, line 44](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/495096.lean#L44).

## `Mathoverflow495096.mathoverflow_495096.variants.sqrt_three`

Open: stated without proof.

> The series
> $\sum_{k\ge0}(38\sqrt{3}(2k+1)-49)\frac{(-1)^kA_k}{(1351+780\sqrt{3})^k}$
> converges to $\frac{26+15\sqrt{3}}{\pi}$.

```lean
theorem mathoverflow_495096.variants.sqrt_three :
    HasSum (fun k : ℕ =>
      (38 * Real.sqrt 3 * (2 * (k : ℝ) + 1) - 49) * (-1 : ℝ) ^ k * (apery k : ℝ) /
        (1351 + 780 * Real.sqrt 3) ^ k)
      ((26 + 15 * Real.sqrt 3) / Real.pi)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [33 Special functions](../../by-subject/part-02/33-special-functions/README.md). Declared in [FormalConjectures/Mathoverflow/495096.lean, line 55](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/495096.lean#L55).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/495096.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/495096.lean)
- [mathoverflow/495096](https://mathoverflow.net/questions/495096)
