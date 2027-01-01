---
declaration: theorem
origin: cited
lean: SafePrimeGenerator.infinite_safe_primes_two_generates_subgroup, SafePrimeGenerator.infinite_safe_primes_two_primitive_root
statement: formalized
---

# Diffie--Hellman safe primes with generator 2

> A safe prime is a prime $p$ with $(p-1)/2$ prime. Finite-field Diffie--Hellman groups in TLS use
> safe primes, and the generator $2$ is common. If $p \equiv 7 \pmod 8$ then $2$ is a square and
> generates the subgroup of prime order $(p-1)/2$. If $p \equiv 3 \pmod 8$ then $2$ is a primitive
> root. [Dickson's conjecture](https://en.wikipedia.org/wiki/Dickson%27s_conjecture) implies that
> both kinds of safe prime are infinite: the two statements are its special cases for the pairs
> $(4n+3, 8n+7)$ and $(4n+1, 8n+3)$. Whenever both members of a pair are prime, the second
> member $p$ is a safe prime, with $p \equiv 7 \pmod 8$ in the first pair and
> $p \equiv 3 \pmod 8$ in the second. Neither infinitude is known.
>
> *References:*
> - [RFC 7919: Negotiated Finite Field Diffie-Hellman Ephemeral Parameters for TLS](https://www.rfc-editor.org/rfc/rfc7919)
> - [Wikipedia: Safe and Sophie Germain primes](https://en.wikipedia.org/wiki/Safe_and_Sophie_Germain_primes)

*Quoted from [FormalConjectures/Wikipedia/SafePrimeGenerator.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/SafePrimeGenerator.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `SafePrimeGenerator.infinite_safe_primes_two_generates_subgroup`

Open: stated without proof.

> There are infinitely many safe primes $p$ such that $2$ generates the subgroup of prime order
> $(p-1)/2$ of $(\mathbb{Z}/p\mathbb{Z})^\times$.

```lean
theorem infinite_safe_primes_two_generates_subgroup :
    {p : ℕ | p.Prime ∧ ((p - 1) / 2).Prime ∧ orderOf (2 : ZMod p) = (p - 1) / 2}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/SafePrimeGenerator.lean, line 46](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/SafePrimeGenerator.lean#L46).

## `SafePrimeGenerator.infinite_safe_primes_two_primitive_root`

Open: stated without proof.

> There are infinitely many safe primes $p$ such that $2$ is a primitive root modulo $p$.

```lean
theorem infinite_safe_primes_two_primitive_root :
    {p : ℕ | p.Prime ∧ ((p - 1) / 2).Prime ∧ orderOf (2 : ZMod p) = p - 1}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/SafePrimeGenerator.lean, line 54](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/SafePrimeGenerator.lean#L54).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/SafePrimeGenerator.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/SafePrimeGenerator.lean)
- [RFC 7919: Negotiated Finite Field Diffie-Hellman Ephemeral Parameters for TLS](https://www.rfc-editor.org/rfc/rfc7919)
