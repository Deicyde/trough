---
declaration: theorem
origin: cited
lean: LessFortunateNumber.carpenter_conjecture
statement: formalized
---

# Less-fortunate numbers and Carpenter's conjecture

> Let $P_n = p_n\#$ be the product of the first $n$ primes (the primorial of the $n$-th prime).
> Reo Fortune conjectured that if $q$ is the smallest prime greater than $P_n + 1$, then $q - P_n$
> is prime; these differences are the *Fortunate numbers*, and Fortune's conjecture is formalized in
> `FormalConjectures.Wikipedia.FortuneConjecture`.
>
> Paul Carpenter proposed a companion sequence: let $q$ be the greatest prime less than $P_n - 1$,
> and call $P_n - q$ the $n$-th *less-fortunate number* (also *lesser fortunate number*). The
> sequence begins $3, 7, 11, 13, 17, 29, 23, 43, \dots$. Carpenter conjectured that every
> less-fortunate number is prime.
>
> *References:*
> - [Wikipedia, Fortunate number](https://en.wikipedia.org/wiki/Fortunate_number)
> - [PrimePages glossary, Fortunate number](https://t5k.org/glossary/page.php?sort=FortunateNumber)

*Quoted from [FormalConjectures/Wikipedia/LessFortunateNumber.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LessFortunateNumber.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 4 test statements, counted here but not shown.

## `LessFortunateNumber.carpenter_conjecture`

Open: stated without proof.

> **Carpenter's conjecture.** Every less-fortunate number is prime.

```lean
theorem carpenter_conjecture : ∀ n, (lessFortunateNumber n).Prime
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/LessFortunateNumber.lean, line 60](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LessFortunateNumber.lean#L60).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/LessFortunateNumber.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LessFortunateNumber.lean)
- [Wikipedia, Fortunate number](https://en.wikipedia.org/wiki/Fortunate_number)
