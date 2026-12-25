---
declaration: theorem
origin: cited
lean: LeylandPrime.infinite_leyland_primes
statement: formalized
---

# Leyland primes

> A *Leyland number* is a number of the form $x^y + y^x$ where $x$ and $y$ are integers greater
> than $1$. A *Leyland prime* is a Leyland number that is prime. The first Leyland primes are
>
> $$3^2 + 2^3 = 17, \qquad 9^2 + 2^9 = 593, \qquad 15^2 + 2^{15} = 32993, \qquad
> 21^2 + 2^{21} = 2097593.$$
>
> If $x^y + y^x$ is an odd prime, then $x$ and $y$ are coprime and of opposite parity.
>
> As for many other families of primes defined by exponential expressions, it is not known whether
> there are infinitely many Leyland primes.
>
> *References:*
> - [Wikipedia, Leyland number: Leyland primes](https://en.wikipedia.org/wiki/Leyland_number#Leyland_primes)
> - [OEIS A094133](https://oeis.org/A094133)
> - [MathWorld, Leyland Prime](https://mathworld.wolfram.com/LeylandPrime.html)

*Quoted from [FormalConjectures/Wikipedia/LeylandPrime.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/LeylandPrime.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 4 test statements, counted here but not shown.

## `LeylandPrime.infinite_leyland_primes`

Open: stated without proof.

> **Leyland prime question.** Are there infinitely many Leyland primes, i.e. primes of the form
> $x^y + y^x$ with integers $x, y > 1$?

```lean
theorem infinite_leyland_primes : {n : ℕ | IsLeylandPrime n}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/LeylandPrime.lean, line 57](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/LeylandPrime.lean#L57).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/LeylandPrime.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/LeylandPrime.lean)
- [Wikipedia, Leyland number: Leyland primes](https://en.wikipedia.org/wiki/Leyland_number#Leyland_primes)
