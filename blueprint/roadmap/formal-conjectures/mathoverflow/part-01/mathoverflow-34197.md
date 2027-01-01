---
declaration: theorem
origin: cited
lean: Mathoverflow34197.mathoverflow_34197
statement: formalized
---

# Mathoverflow 34197

> Does every odd prime $p$ start a three-term arithmetic progression of primes?
> That is, is there a positive integer $k$ such that $p + k$ and $p + 2k$ are both prime?
>
> *References:*
> - [mathoverflow/34197](https://mathoverflow.net/questions/34197), asked by user
>   [*Charles*](https://mathoverflow.net/users/6043/charles).
> - [OEIS A120627](https://oeis.org/A120627)

*Quoted from [FormalConjectures/Mathoverflow/34197.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/34197.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow34197.mathoverflow_34197`

Open: stated without proof.

> For every prime $p > 2$, is there a positive integer $k$ such that
> $p$, $p + k$ and $p + 2k$ are all prime?

```lean
theorem mathoverflow_34197 :
    ∀ p : ℕ, p.Prime → 2 < p →
      ∃ k : ℕ, 0 < k ∧ (p + k).Prime ∧ (p + 2 * k).Prime
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/34197.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/34197.lean#L40).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/34197.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/34197.lean)
- [mathoverflow/34197](https://mathoverflow.net/questions/34197)
