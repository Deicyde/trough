---
declaration: theorem
origin: cited
lean: Arxiv.«2401.00270».infinite_bcc_primes, Arxiv.«2401.00270».bcc_primes_asymptotic
statement: formalized
---

# BCC primes and pseudo-real Riemann surfaces

> Bujalance, Cirre and Conder study the maximum order of an abelian group of automorphisms of a
> pseudo-real Riemann surface. Their extremal genera have the form $g = p + 1$, where $p$ is a
> *BCC prime*: a prime $p$ such that every prime factor $q$ of $p + 2$ satisfies
> $q \equiv -1 \pmod{4}$. The first BCC primes are
> $5, 7, 17, 19, 29, 31, 41, 47, 61, 67, 79, 97, 101, 127, 131, 137$.
>
> It is not known whether there are infinitely many BCC primes. Iwaniec's theorem gives infinitely
> many primes $p$ such that every prime factor of $p + 2$ is $\equiv 1 \pmod{4}$, but the case $-1$ is
> open. A Hardy–Littlewood style heuristic gives an asymptotic count with the explicit constant
> $c'$ of equation (29), which is numerically about $0.8981$.
>
> *Reference:* [A number-theoretic problem concerning pseudo-real Riemann surfaces](https://arxiv.org/abs/2401.00270)
>
> **A number-theoretic problem concerning pseudo-real Riemann surfaces**
> by *Gareth A. Jones, Alexander K. Zvonkin*

*Quoted from [FormalConjectures/Arxiv/2401.00270/BCCPrimes.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2401.00270/BCCPrimes.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Arxiv.«2401.00270».infinite_bcc_primes`

Open: stated without proof.

> **Conjecture 1.3** (Bujalance, Cirre, Conder): there are infinitely many BCC primes.

```lean
theorem infinite_bcc_primes : {p : ℕ | IsBCCPrime p}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2401.00270/BCCPrimes.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2401.00270/BCCPrimes.lean#L53).

## `Arxiv.«2401.00270».bcc_primes_asymptotic`

Open: stated without proof.

> **Conjecture 6.1** (Jones, Zvonkin): the number of BCC primes $p \le x$ is asymptotic to
> $c' \int_2^x dt / (\ln t)^{3/2}$, where $c'$ is the constant `bccConstant` of equation (29).

```lean
theorem bcc_primes_asymptotic :
    (fun x : ℕ => ({p : ℕ | p ≤ x ∧ IsBCCPrime p}.ncard : ℝ)) ~[atTop]
      fun x : ℕ => bccConstant * ∫ t in (2 : ℝ)..x, Real.log t ^ (-(3 / 2 : ℝ))
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2401.00270/BCCPrimes.lean, line 75](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2401.00270/BCCPrimes.lean#L75).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2401.00270/BCCPrimes.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2401.00270/BCCPrimes.lean)
- [A number-theoretic problem concerning pseudo-real Riemann surfaces](https://arxiv.org/abs/2401.00270)
