---
declaration: theorem
origin: cited
lean: SociableNumber.exists_isSociableOfOrder_three
statement: formalized
---

# Sociable numbers

> The *aliquot sum* $s(n)$ of a positive integer $n$ is the sum of its proper divisors (all positive
> divisors of $n$ except $n$ itself). A positive integer $n$ is a **sociable number** of order $k$
> if $k$ is the smallest positive integer with $s^k(n) = n$, where $s^k$ denotes the $k$-fold
> iteration of $s$. Sociable numbers of order $1$ are the perfect numbers, and sociable numbers of
> order $2$ are the amicable numbers. The first sociable sequences of order greater than $2$ were
> found by Poulet in 1918: a cycle of order $5$ starting at $12496$, and a cycle of order $28$
> starting at $14316$. The order-$4$ cycle starting at $1264460$ was discovered later.
>
> No sociable number of order $3$ is known, and it is an open question whether any exist.
>
> *References:*
> - [Wikipedia, Sociable number](https://en.wikipedia.org/wiki/Sociable_number)
> - [OEIS A122726](https://oeis.org/A122726) (sociable numbers of order greater than 2)
> - [OEIS A072891](https://oeis.org/A072891) (sociable numbers of order 5)
> - P. Poulet, Question 4865, *L'Intermédiaire des Mathématiciens* **25** (1918), 100–101.
> - P. Bratley, F. Lunnon and J. McKay, *Amicable numbers and their distribution*,
>   Math. Comp. **24** (1970), 431–432.

*Quoted from [FormalConjectures/Wikipedia/SociableNumber.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/SociableNumber.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 5 test statements, counted here but not shown.

## `SociableNumber.exists_isSociableOfOrder_three`

Open: stated without proof.

> **Sociable numbers of order 3.** Does there exist a sociable number of order $3$? None is known.

```lean
theorem exists_isSociableOfOrder_three : ∃ n : ℕ, IsSociableOfOrder n 3
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/SociableNumber.lean, line 78](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/SociableNumber.lean#L78).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/SociableNumber.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/SociableNumber.lean)
- [Wikipedia, Sociable number](https://en.wikipedia.org/wiki/Sociable_number)
