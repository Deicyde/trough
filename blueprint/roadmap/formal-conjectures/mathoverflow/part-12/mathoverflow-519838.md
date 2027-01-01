---
declaration: theorem
origin: cited
lean: Mathoverflow519838.mathoverflow_519838
statement: formalized
---

# Mathoverflow 519838

> Are there infinitely many primes $p$ such that $2$ is a primitive root modulo $p$ and $p$ is
> not a Wieferich prime, that is, $2^{p-1}\not\equiv 1\pmod{p^2}$?
>
> *References:*
> - [mathoverflow/519838](https://mathoverflow.net/questions/519838), asked by user
>   [*Euro Vidal Sampaio*](https://mathoverflow.net/users/547394/euro-vidal-sampaio).

*Quoted from [FormalConjectures/Mathoverflow/519838.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519838.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow519838.mathoverflow_519838`

Open: stated without proof.

> Are there infinitely many primes modulo which $2$ is a primitive root and which are not
> Wieferich primes?

```lean
theorem mathoverflow_519838 :
    {p : ℕ | p.Prime ∧ orderOf (2 : ZMod p) = p - 1 ∧ ¬ IsWieferichPrime p}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/519838.lean, line 38](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519838.lean#L38).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/519838.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519838.lean)
- [mathoverflow/519838](https://mathoverflow.net/questions/519838)
