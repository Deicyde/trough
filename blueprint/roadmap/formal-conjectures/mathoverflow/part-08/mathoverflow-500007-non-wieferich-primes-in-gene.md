---
declaration: theorem
origin: cited
lean: Mathoverflow500007.mathoverflow_500007, Mathoverflow500007.mathoverflow_500007.variants.three_mod_four
statement: formalized
---

# Mathoverflow 500007: Non-Wieferich primes in general arithmetic progressions

> A prime $p$ is Wieferich to base $a$ if $a^{p-1}\equiv 1\pmod{p^2}$. Graves and Murty proved,
> assuming the $abc$ conjecture, that for fixed $a\ge2$ and $k$ there are infinitely many
> non-Wieferich primes $p\equiv 1\pmod k$. The question asks about general residue classes
> coprime to the modulus, and in particular about primes congruent to $3$ modulo $4$.
>
> *References:*
> - [mathoverflow/500007](https://mathoverflow.net/questions/500007).
> - Asked by [*Firebolt2222*](https://mathoverflow.net/users/527260/firebolt2222).

*Quoted from [FormalConjectures/Mathoverflow/500007.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/500007.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Mathoverflow500007.mathoverflow_500007`

Open: stated without proof.

> For every integer $a\ge2$ and all coprime integers $b$ and $k$ with $k\ge1$, are there
> infinitely many primes $p\equiv b\pmod k$ that are not Wieferich to base $a$?

```lean
theorem mathoverflow_500007 :
    ∀ a k b : ℕ, 2 ≤ a → 0 < k → Nat.Coprime b k →
      {p : ℕ | p.Prime ∧ p ≡ b [MOD k] ∧ ¬ IsWieferichPrimeBase a p}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/500007.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/500007.lean#L40).

## `Mathoverflow500007.mathoverflow_500007.variants.three_mod_four`

Open: stated without proof.

> For every integer $a\ge2$, are there infinitely many primes $p\equiv 3\pmod 4$ that are
> not Wieferich to base $a$?

```lean
theorem mathoverflow_500007.variants.three_mod_four :
    ∀ a : ℕ, 2 ≤ a →
      {p : ℕ | p.Prime ∧ p ≡ 3 [MOD 4] ∧ ¬ IsWieferichPrimeBase a p}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/500007.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/500007.lean#L48).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/500007.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/500007.lean)
- [mathoverflow/500007](https://mathoverflow.net/questions/500007)
