---
declaration: theorem
origin: cited
lean: OeisA60003.not_forall_odd_composite_isPrimePlusTwiceSquare, OeisA60003.no_other_odd_composite_stern_number
statement: formalized
---

# Odd composite numbers not of the form prime $+ 2 \times \text{square}$

> Christian Goldbach conjectured in a 1752 letter to Leonhard Euler that every odd integer $n > 1$
> can be written in the form $p + 2a^2$ for some prime $p$ and integer $a \ge 0$ (allowing $a = 0$
> when $n$ itself is prime). Moritz Abraham Stern (1854) found that the odd composite numbers
> $5777 = 53 \times 109$ and $5993 = 13 \times 461$ cannot be written in this form.
>
> Laurent Hodges (1993) and Richard K. Guy (*Unsolved Problems in Number Theory*, Problem A19) asked
> whether $5777$ and $5993$ are the only odd composite numbers not of the form $p + 2a^2$.
>
> *References:*
> - [A060003](https://oeis.org/A060003)
> - Richard K. Guy, *Unsolved Problems in Number Theory* (3rd ed.), Problem A19.
> - Laurent Hodges, "A lesser-known Goldbach conjecture", *Mathematics Magazine* 66 (1993), 45–47.

*Quoted from [FormalConjectures/OEIS/60003.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/60003.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 1 open and 1 solved. It also has 2 test statements, counted here but not shown.

## `OeisA60003.not_forall_odd_composite_isPrimePlusTwiceSquare`

Proved here.

> Goldbach's 1752 conjecture that every odd composite number is of the form $p + 2a^2$ is false.

```lean
theorem not_forall_odd_composite_isPrimePlusTwiceSquare :
    ¬ ∀ n : ℕ, Odd n → 1 < n → ¬ Nat.Prime n → IsPrimePlusTwiceSquare n
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/60003.lean, line 73](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/60003.lean#L73).

## `OeisA60003.no_other_odd_composite_stern_number`

Open: stated without proof.

> Are 5777 and 5993 the only odd composite exceptions?

```lean
theorem no_other_odd_composite_stern_number :
    ∀ n > 5993, Odd n → ¬ Nat.Prime n → IsPrimePlusTwiceSquare n
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/60003.lean, line 82](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/60003.lean#L82).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/60003.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/60003.lean)
- [A060003](https://oeis.org/A060003)
