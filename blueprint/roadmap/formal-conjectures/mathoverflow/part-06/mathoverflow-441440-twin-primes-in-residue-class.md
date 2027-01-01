---
declaration: theorem
origin: cited
lean: Mathoverflow441440.mathoverflow_441440, Mathoverflow441440.mathoverflow_441440.variants.conditional
statement: formalized
---

# Mathoverflow 441440: Twin primes in residue classes

> For an odd prime $p$, the condition $4 \mid p + 1$ means $p \equiv 3 \pmod 4$. More generally,
> one can ask whether twin primes occur infinitely often in every residue class $a \pmod m$ for
> which both $a$ and $a + 2$ are coprime to $m$, assuming the twin prime conjecture.
>
> *References:*
> - [mathoverflow/441440](https://mathoverflow.net/questions/441440).
> - Asked by [*Jon Aycock*](https://mathoverflow.net/users/141571/jon-aycock).

*Quoted from [FormalConjectures/Mathoverflow/441440.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/441440.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Mathoverflow441440.mathoverflow_441440`

Open: stated without proof.

> Are there infinitely many twin primes $p$ and $p + 2$ such that $p + 1$ is divisible
> by $4$?

```lean
theorem mathoverflow_441440 :
    {p : ℕ | p.Prime ∧ (p + 2).Prime ∧ 4 ∣ p + 1}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/441440.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/441440.lean#L40).

## `Mathoverflow441440.mathoverflow_441440.variants.conditional`

Open: stated without proof.

> Assuming that there are infinitely many twin primes, is it true that for every modulus
> $m > 0$ and every residue $a$ with $\gcd(a, m) = \gcd(a + 2, m) = 1$, there are infinitely many
> twin primes $p$ and $p + 2$ with $p \equiv a \pmod m$?

```lean
theorem mathoverflow_441440.variants.conditional :
    {p : ℕ | p.Prime ∧ (p + 2).Prime}.Infinite →
      ∀ m a : ℕ, 0 < m → Nat.Coprime a m → Nat.Coprime (a + 2) m →
        {p : ℕ | p.Prime ∧ (p + 2).Prime ∧ p ≡ a [MOD m]}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/441440.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/441440.lean#L48).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/441440.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/441440.lean)
- [mathoverflow/441440](https://mathoverflow.net/questions/441440)
