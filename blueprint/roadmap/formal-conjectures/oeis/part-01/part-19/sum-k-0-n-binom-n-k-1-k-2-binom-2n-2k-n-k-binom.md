---
declaration: theorem
origin: cited
lean: OeisA364111.conjecture, OeisA364111.conjecture_general
statement: formalized
---

# $\sum_{k=0}^{n} \binom{n+k-1}{k}^2 \binom{2n-2k}{n-k} \binom{2k}{k}$

> The sequence is
>
> $$a(n) = \sum_{k=0}^{n} \binom{n+k-1}{k}^2 \binom{2n-2k}{n-k} \binom{2k}{k}.$$
>
> It is a variant of the Domb numbers (A002895), where $\binom{n}{k}^2$ is replaced by
> $\binom{n+k-1}{k}^2$.
>
> *References:*
> - [A364111](https://oeis.org/A364111), Peter Bala, 2023.
> - [OS13] R. Osburn and B. Sahu, *A supercongruence for generalized Domb numbers*,
>   [arXiv:1201.6195](https://arxiv.org/abs/1201.6195), *Funct. Approx. Comment. Math.* **48**
>   (2013), 29–36.

*Quoted from [FormalConjectures/OEIS/364111.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/364111.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 solved. It also has 6 test statements, counted here but not shown.

## `OeisA364111.conjecture`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-16-000004](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-16-000004).

> "The supercongruences A002895(n*p^r) == A002895(n*p^(r-1)) (mod p^(3*r)) hold for all primes
> p >= 5 and positive integers n and r (see Osburn and Sahu). We conjecture that the present
> sequence satisfies the same supercongruences."
> - Peter Bala, Jul 07 2023.
>
> Proved by Wentao Li, with AI assistance, by Coster's method as used by Osburn and Sahu
> [OS13].

```lean
theorem conjecture {p : ℕ} (hp : p.Prime) (hp5 : 5 ≤ p) {n r : ℕ} (hn : 0 < n) (hr : 0 < r) :
    a (n * p ^ r) ≡ a (n * p ^ (r - 1)) [MOD p ^ (3 * r)]
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/364111.lean, line 87](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/364111.lean#L87).

## `OeisA364111.conjecture_general`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-16-000004](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-16-000004).

> "More generally, let A >= 2, B and C be positive integers. Then we conjecture that the sequence
> whose terms are given by Sum_{k = 0..n} binomial(n+k-1,k)^A * binomial(2*n-2*k,n-k)^B *
> binomial(2*k,k)^C also satisfies the same supercongruences."
> - Peter Bala, Jul 07 2023.
>
> Proved by Wentao Li, with AI assistance, by Coster's method as used by Osburn and Sahu.

```lean
theorem conjecture_general {A B C : ℕ} (hA : 2 ≤ A) (hB : 1 ≤ B) (hC : 1 ≤ C) {p : ℕ}
    (hp : p.Prime) (hp5 : 5 ≤ p) {n r : ℕ} (hn : 0 < n) (hr : 0 < r) :
    b A B C (n * p ^ r) ≡ b A B C (n * p ^ (r - 1)) [MOD p ^ (3 * r)]
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/364111.lean, line 101](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/364111.lean#L101).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/364111.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/364111.lean)
- [A364111](https://oeis.org/A364111)
