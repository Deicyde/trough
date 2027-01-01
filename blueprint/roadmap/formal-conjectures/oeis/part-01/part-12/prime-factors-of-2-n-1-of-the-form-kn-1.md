---
declaration: theorem
origin: cited
lean: OeisA182590.a_eq_of_prime, OeisA182590.conjecture, OeisA182590.conjecture_lt
statement: formalized
---

# Prime factors of $2^n - 1$ of the form $kn + 1$

> A182590: $a(n)$ is the number of distinct prime factors of $2^n - 1$ of the form $kn + 1$
> (offset $2$). A46800: the number of distinct prime factors of $2^n - 1$.
>
> T. Ordowski (OEIS, 2017) notes that $a(n) = A46800(n)$ whenever $n$ is prime, since $2$ has
> multiplicative order $n$ modulo every prime factor $p$ of $2^n - 1$, so $n \mid p - 1$ (proved
> below), and conjectures the converse: if $a(n) = A46800(n)$, then $n$ is prime. Equivalently,
> $a(n) < A46800(n)$ for every composite $n$.
>
> *References:*
> - [A182590](https://oeis.org/A182590)
> - [A46800](https://oeis.org/A046800)

*Quoted from [FormalConjectures/OEIS/182590.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/182590.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 2 open and 1 textbook result. It also has 4 test statements, counted here but not shown.

## `OeisA182590.a_eq_of_prime`

Textbook result, proved here.

> If $n$ is prime, every prime factor $p$ of $2^n - 1$ satisfies $p \equiv 1 \pmod n$: the order
> of $2$ modulo $p$ divides the prime $n$ and is not $1$, so it is $n$, and it divides $p - 1$.
> This is a classical consequence of Fermat's little theorem.

```lean
theorem a_eq_of_prime {n : ℕ} (hn : n.Prime) : a n = A46800 n
```

Category `textbook`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/182590.lean, line 80](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/182590.lean#L80).

## `OeisA182590.conjecture`

Open: stated without proof.

> **Ordowski's conjecture** (OEIS A182590): if every prime factor of $2^n - 1$ has the form
> $kn + 1$, then $n$ is prime.

```lean
theorem conjecture : ∀ n : ℕ, 2 ≤ n → a n = A46800 n → n.Prime
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/182590.lean, line 111](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/182590.lean#L111).

## `OeisA182590.conjecture_lt`

Open: stated without proof.

> The equivalent form asked in the OEIS entry: is $a(n) < A46800(n)$ for every composite $n$?

```lean
theorem conjecture_lt : ∀ n : ℕ, 2 ≤ n → ¬ n.Prime → a n < A46800 n
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/182590.lean, line 116](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/182590.lean#L116).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/182590.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/182590.lean)
- [A182590](https://oeis.org/A182590)
