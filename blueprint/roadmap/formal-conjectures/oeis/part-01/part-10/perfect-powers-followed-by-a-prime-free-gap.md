---
declaration: theorem
origin: cited
lean: OeisA116086.conjecture_finite, OeisA116086.redmond_sun
statement: formalized
---

# Perfect powers followed by a prime-free gap

> This sequence lists the perfect powers $n$ such that there is no prime between $n$ and the next
> larger perfect power. A perfect power is a number $x^a$ with $x > 1$ and $a > 1$. The known
> terms are $8, 25, 32, 121, 2187, 3125, 32761, 79507, 97336, 503284356$.
>
> *References:*
> - [A116086](https://oeis.org/A116086)
> - [PlanetMath, *Redmond-Sun conjecture*](https://planetmath.org/redmondsunconjecture)

*Quoted from [FormalConjectures/OEIS/116086.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/116086.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 4 test statements and 1 API statement, counted here but not shown.

## `OeisA116086.conjecture_finite`

Open: stated without proof.

> "There is a conjecture that this sequence is finite." — [A116086](https://oeis.org/A116086)

```lean
theorem conjecture_finite : {n | A n}.Finite
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/116086.lean, line 92](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/116086.lean#L92).

## `OeisA116086.redmond_sun`

Open: stated without proof.

> "Conjecture. (Stephen Redmond & Zhi-Wei Sun) Given positive integers $x$ and $y$, and exponents
> $a$ and $b$ (with all these numbers being greater than $1$), if $x^a \neq y^b$, then between
> $x^a$ and $y^b$ there are always primes, with only the following ten exceptions: [...]"
> — [PlanetMath](https://planetmath.org/redmondsunconjecture)
>
> We order the two perfect powers as $m < n$. The exceptions are listed in `exceptions`.

```lean
theorem redmond_sun (m n : ℕ) (hm : m.IsPerfectPower) (hn : n.IsPerfectPower) (hmn : m < n)
    (hex : (m, n) ∉ exceptions) : ∃ p, p.Prime ∧ m < p ∧ p < n
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/116086.lean, line 111](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/116086.lean#L111).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/116086.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/116086.lean)
- [A116086](https://oeis.org/A116086)
