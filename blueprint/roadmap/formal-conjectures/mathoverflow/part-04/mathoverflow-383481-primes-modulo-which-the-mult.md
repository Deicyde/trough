---
declaration: theorem
origin: cited
lean: Mathoverflow383481.mathoverflow_383481
statement: formalized
---

# Mathoverflow 383481: Primes modulo which the multiplicative order of two is small

> This file asks whether, for some fixed $\varepsilon \in (0,1)$, the primes $p$ for which the
> multiplicative order of $2$ modulo $p$ is $O(p^\varepsilon)$ have positive density among all
> primes.
>
> *References:*
> - [mathoverflow/383481](https://mathoverflow.net/questions/383481).
> - Asked by [*KhashF*](https://mathoverflow.net/users/128556/khashf).

*Quoted from [FormalConjectures/Mathoverflow/383481.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/383481.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow383481.mathoverflow_383481`

Open: stated without proof.

> Are there $\varepsilon \in (0,1)$ and $C > 0$ such that the odd primes $p$ with
> $\operatorname{ord}_p(2) \le C p^\varepsilon$ have positive density in the set of primes?

```lean
theorem mathoverflow_383481 :
    ∃ ε : ℝ, 0 < ε ∧ ε < 1 ∧ ∃ C : ℝ, 0 < C ∧
      {p : ℕ | p.Prime ∧ p ≠ 2 ∧
        (orderOf (2 : ZMod p) : ℝ) ≤ C * (p : ℝ) ^ ε}.HasPosDensity {p : ℕ | p.Prime}
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/383481.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/383481.lean#L40).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/383481.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/383481.lean)
- [mathoverflow/383481](https://mathoverflow.net/questions/383481)
