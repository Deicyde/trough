---
declaration: theorem
origin: cited
lean: Mathoverflow497117.mathoverflow_497117
statement: formalized
---

# Mathoverflow 497117

> The author conjectures that
>
> $$\lfloor 1.5^n\rfloor>\frac{3^n+1.5^n}{2^n}-1$$
>
> for every integer $n>1$. Equivalently, $1-\{(3/2)^n\}>(3/4)^n$. As noted in the answer,
> Mahler (1957) proved that this inequality has only finitely many counterexamples.
>
> *References:*
> - [mathoverflow/497117](https://mathoverflow.net/questions/497117), asked by user
>   [*Lhachimi*](https://mathoverflow.net/users/557463/lhachimi).

*Quoted from [FormalConjectures/Mathoverflow/497117.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/497117.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow497117.mathoverflow_497117`

Open: stated without proof.

> For every integer $n>1$, $\lfloor 1.5^n\rfloor>(3^n+1.5^n)/2^n-1$.

```lean
theorem mathoverflow_497117 :
    ∀ n : ℕ, 1 < n →
      (⌊(3 / 2 : ℝ) ^ n⌋ : ℝ) >
        ((3 : ℝ) ^ n + (3 / 2 : ℝ) ^ n) / (2 : ℝ) ^ n - 1
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/497117.lean, line 39](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/497117.lean#L39).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/497117.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/497117.lean)
- [mathoverflow/497117](https://mathoverflow.net/questions/497117)
