---
declaration: theorem
origin: cited
lean: HappyBase.happy_bases
statement: formalized
---

# Happy bases

> *Reference:* [Wikipedia](https://en.wikipedia.org/wiki/Happy_number#Happy_bases)
>
> Fix a base $b \ge 2$. Starting from a positive integer $n$, repeatedly replace the number by the
> sum of the squares of its digits in base $b$. The number $n$ is *$b$-happy* if this process
> eventually reaches $1$. The base $b$ is a *happy base* if every positive integer is $b$-happy.
>
> Bases $2$ and $4$ are happy, and every other base up to $5 \cdot 10^8$ is known not to be happy.
> It is an open question whether $2$ and $4$ are the only happy bases.

*Quoted from [FormalConjectures/Wikipedia/HappyBase.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/HappyBase.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 4 test statements, counted here but not shown.

## `HappyBase.happy_bases`

Open: stated without proof.

> **Happy bases.** Are $2$ and $4$ the only happy bases?

```lean
theorem happy_bases : ∀ b : ℕ, IsHappyBase b ↔ b = 2 ∨ b = 4
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/HappyBase.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/HappyBase.lean#L51).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/HappyBase.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/HappyBase.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Happy_number#Happy_bases)
