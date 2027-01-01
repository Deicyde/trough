---
declaration: theorem
origin: cited
lean: QuartanPrime.infinite_quartan_primes, QuartanPrime.IsQuartanPrime.mod_sixteen_eq_one
statement: formalized
---

# Quartan primes

> A *quartan prime* is a prime number of the form $x^4 + y^4$ where $x$ and $y$ are positive
> integers. The smallest quartan prime is $2 = 1^4 + 1^4$, and the first few odd quartan primes
> are $17 = 1^4 + 2^4$, $97 = 2^4 + 3^4$, $257 = 1^4 + 4^4$, $337 = 3^4 + 4^4$,
> $641 = 2^4 + 5^4$, $881 = 4^4 + 5^4$. Every odd quartan prime is congruent to $1 \pmod{16}$.
>
> It is a classical open question whether there are infinitely many quartan primes. This would
> follow from the Bateman–Horn conjecture (for instance from the case $1 + y^4$), but is not
> known unconditionally; by contrast, Friedlander and Iwaniec proved that there are infinitely
> many primes of the form $x^2 + y^4$.
>
> *References:*
> - [Wikipedia, Quartan prime](https://en.wikipedia.org/wiki/Quartan_prime)
> - [OEIS A002645](https://oeis.org/A002645)
> - J. Friedlander and H. Iwaniec, *The polynomial $X^2 + Y^4$ captures its primes*,
>   Ann. of Math. 148 (1998), 945–1040.

*Quoted from [FormalConjectures/Wikipedia/QuartanPrime.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/QuartanPrime.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 1 open and 1 textbook result. It also has 5 test statements, counted here but not shown.

## `QuartanPrime.infinite_quartan_primes`

Open: stated without proof.

> **Quartan prime question.** Are there infinitely many primes of the form $x^4 + y^4$ with
> positive integers $x$ and $y$?

```lean
theorem infinite_quartan_primes : {p : ℕ | IsQuartanPrime p}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/QuartanPrime.lean, line 55](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/QuartanPrime.lean#L55).

## `QuartanPrime.IsQuartanPrime.mod_sixteen_eq_one`

Textbook result, proved here.

> Every odd quartan prime is congruent to $1 \pmod{16}$.

```lean
theorem IsQuartanPrime.mod_sixteen_eq_one {p : ℕ} (hp : IsQuartanPrime p) (hodd : Odd p) :
    p % 16 = 1
```

Category `textbook`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/QuartanPrime.lean, line 95](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/QuartanPrime.lean#L95).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/QuartanPrime.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/QuartanPrime.lean)
- [Wikipedia, Quartan prime](https://en.wikipedia.org/wiki/Quartan_prime)
