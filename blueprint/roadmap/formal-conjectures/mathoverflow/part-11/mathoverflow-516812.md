---
declaration: theorem
origin: cited
lean: Mathoverflow516812.mathoverflow_516812
statement: formalized
---

# Mathoverflow 516812

> Does every base $b \geq 2$ have a composite repunit that becomes prime when exactly one of its
> internal digits is changed from $1$ to $0$?
>
> The repunit $R_n(b)$ consists of $n$ digits equal to $1$ in base $b$. Changing the digit in
> position $k$, where $1 \leq k \leq n - 2$, gives $R_n(b) - b^k$.
>
> *References:*
> - [mathoverflow/516812](https://mathoverflow.net/questions/516812), asked by user
>   [*何沛轩*](https://mathoverflow.net/users/563102/%e4%bd%95%e6%b2%9b%e8%bd%a9).
> - [OEIS A034093](https://oeis.org/A034093)
> - [OEIS A065083](https://oeis.org/A065083)

*Quoted from [FormalConjectures/Mathoverflow/516812.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/516812.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow516812.mathoverflow_516812`

Open: stated without proof.

> For every base $b \geq 2$, is there a composite repunit $R_n(b)$ and an internal position
> $k$ such that $R_n(b) - b^k$ is prime?

```lean
theorem mathoverflow_516812 :
    ∀ b : ℕ, 2 ≤ b → ∃ n k : ℕ, 3 ≤ n ∧ 1 ≤ k ∧ k ≤ n - 2 ∧
      (Goormaghtigh.repunit b n).Composite ∧
      (Goormaghtigh.repunit b n - b ^ k).Prime
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/516812.lean, line 44](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/516812.lean#L44).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/516812.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/516812.lean)
- [mathoverflow/516812](https://mathoverflow.net/questions/516812)
