---
declaration: theorem
origin: cited
lean: Mathoverflow506281.mathoverflow_506281
statement: formalized
---

# Mathoverflow 506281

> A positive integer is weird if it is abundant and cannot be expressed as a sum of distinct proper
> divisors. It is primitive weird if it is weird and has no proper divisor that is weird.
> Does there exist an odd prime $p$ such that $p^3\mid n$ for some primitive weird number $n$?
>
> Weird numbers divisible by the cube of an odd prime are known, for example $70p^3$ for primes
> $p\ge 149$, but these are not primitive.
>
> *References:*
> - [mathoverflow/506281](https://mathoverflow.net/questions/506281), asked by user
>   [*G. Melfi*](https://mathoverflow.net/users/117920/g-melfi).
> - [mathoverflow/505954](https://mathoverflow.net/questions/505954)
> - [A273815](https://oeis.org/A273815)

*Quoted from [FormalConjectures/Mathoverflow/506281.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/506281.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow506281.mathoverflow_506281`

Open: stated without proof.

> Is there a primitive weird number divisible by the cube of an odd prime?

```lean
theorem mathoverflow_506281 :
    ∃ p n : ℕ, p.Prime ∧ Odd p ∧ Erdos470.PrimitiveWeird n ∧ p ^ 3 ∣ n
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/506281.lean, line 44](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/506281.lean#L44).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/506281.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/506281.lean)
- [mathoverflow/506281](https://mathoverflow.net/questions/506281)
