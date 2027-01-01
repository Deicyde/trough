---
declaration: theorem
origin: cited
lean: Mathoverflow243771.mathoverflow_243771
statement: formalized
---

# Mathoverflow 243771

> The author conjectures that for every prime $p > 5$ there exist a prime $q < p$ and an integer
> $m$ with $2 < m < p$ such that $q \equiv m! \pmod p$.
>
> The same post states a second conjecture: for every prime $p$ there exist a prime $q < p^2$ and
> an integer $m$ with $2 < m < p^2$ such that $q \equiv m! \pmod{p^2}$. This second conjecture is
> known to hold: for odd $p$, one can take $q = p$ and $m = 2p - 1$, using Wilson's theorem.
> Only the first conjecture is stated here.
>
> *References:*
> - [mathoverflow/243771](https://mathoverflow.net/questions/243771), asked by user
>   [*Lehs*](https://mathoverflow.net/users/57255/lehs).

*Quoted from [FormalConjectures/Mathoverflow/243771.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/243771.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow243771.mathoverflow_243771`

Open: stated without proof.

> For every prime $p > 5$, some prime $q < p$ is congruent to $m!$ modulo $p$ for some
> integer $m$ with $2 < m < p$.

```lean
theorem mathoverflow_243771 :
    ∀ p : ℕ, p.Prime → 5 < p →
      ∃ q m : ℕ, q.Prime ∧ q < p ∧ 2 < m ∧ m < p ∧ q ≡ m.factorial [MOD p]
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/243771.lean, line 43](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/243771.lean#L43).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/243771.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/243771.lean)
- [mathoverflow/243771](https://mathoverflow.net/questions/243771)
