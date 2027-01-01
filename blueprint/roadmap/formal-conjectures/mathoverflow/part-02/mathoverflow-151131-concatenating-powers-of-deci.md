---
declaration: theorem
origin: cited
lean: Mathoverflow151131.mathoverflow_151131
statement: formalized
---

# Mathoverflow 151131: Concatenating powers of decimal digits and rationality

> Let $\alpha = 0.a_1 a_2 a_3 \cdots$ be the decimal expansion of a real number
> $\alpha \in [0, 1)$, where $a_i$ is the $i$-th decimal digit of $\alpha$. For a positive
> integer $k$, let $\beta$ be the real number $0.{a_1}^k {a_2}^k {a_3}^k \cdots$ obtained by
> concatenating the decimal expansions of the powers $a_1^k, a_2^k, a_3^k, \dots$. For example,
> if $k = 2$ and $\alpha = 0.12345$, then $\beta = 0.1491625$.
>
> For every even $k \geq 4$, is the following true?
>
> $$\text{If } \beta \in \mathbb{Q}, \text{ then } \alpha \in \mathbb{Q}.$$
>
> The asker proved that the answer is no for $k = 2$, with counterexample
> $\alpha = 0.237237723777237777\cdots$, and that the answer is yes for every odd $k \geq 3$.
>
> *References:*
> - [mathoverflow/151131](https://mathoverflow.net/questions/151131).

*Quoted from [FormalConjectures/Mathoverflow/151131.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/151131.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow151131.mathoverflow_151131`

Open: stated without proof.

> For every even $k \geq 4$, if $\beta = 0.{a_1}^k {a_2}^k {a_3}^k \cdots$ is rational, must
> $\alpha = 0.a_1 a_2 a_3 \cdots$ be rational?

```lean
theorem mathoverflow_151131 :
    ∀ k : ℕ, Even k → 4 ≤ k →
      ∀ α : ℝ, 0 ≤ α → α < 1 →
        concatPowers α k ∈ Set.range ((↑) : ℚ → ℝ) →
          α ∈ Set.range ((↑) : ℚ → ℝ)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/151131.lean, line 68](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/151131.lean#L68).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/151131.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/151131.lean)
- [mathoverflow/151131](https://mathoverflow.net/questions/151131)
